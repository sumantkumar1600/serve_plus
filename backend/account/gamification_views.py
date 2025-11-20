"""
Views for gamification features: badges, leaderboards, achievements.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Sum, Q
from django.contrib.auth.models import User
from datetime import datetime, timedelta
from .models import (
    Badge, UserProfile, Achievement, FoodDonation
)
from .serializers import (
    BadgeSerializer, UserProfileSerializer, AchievementSerializer,
    LeaderboardSerializer
)


class BadgeList(APIView):
    """List all available badges"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        badges = Badge.objects.filter(is_active=True)
        serializer = BadgeSerializer(badges, many=True)
        return Response(serializer.data)


class UserProfileView(APIView):
    """Get or update user profile"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data)


class LeaderboardView(APIView):
    """Get leaderboard rankings"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Get query parameters
        period = request.query_params.get('period', 'all')  # all, month, week
        limit = int(request.query_params.get('limit', 10))
        
        # Base queryset
        profiles = UserProfile.objects.select_related('user').annotate(
            badges_count=Count('badges')
        )
        
        # Filter by period
        if period == 'month':
            start_date = datetime.now() - timedelta(days=30)
            # Filter users who donated in last month
            active_users = FoodDonation.objects.filter(
                created_at__gte=start_date
            ).values_list('restaurant__added_by', 'ngo__added_by').distinct()
            user_ids = set([uid for sublist in active_users for uid in sublist if uid])
            profiles = profiles.filter(user_id__in=user_ids)
        elif period == 'week':
            start_date = datetime.now() - timedelta(days=7)
            active_users = FoodDonation.objects.filter(
                created_at__gte=start_date
            ).values_list('restaurant__added_by', 'ngo__added_by').distinct()
            user_ids = set([uid for sublist in active_users for uid in sublist if uid])
            profiles = profiles.filter(user_id__in=user_ids)
        
        # Get top profiles
        top_profiles = profiles.order_by('-total_points')[:limit]
        
        # Build leaderboard data
        leaderboard_data = []
        for rank, profile in enumerate(top_profiles, 1):
            leaderboard_data.append({
                'rank': rank,
                'username': profile.user.username,
                'total_points': profile.total_points,
                'total_donations': profile.total_donations,
                'total_meals_saved': profile.total_meals_saved,
                'level': profile.level,
                'badges_count': profile.badges_count
            })
        
        serializer = LeaderboardSerializer(leaderboard_data, many=True)
        return Response(serializer.data)


class UserAchievements(APIView):
    """Get user's achievements"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        achievements = Achievement.objects.filter(
            user=request.user
        ).select_related('badge').order_by('-achieved_at')
        
        serializer = AchievementSerializer(achievements, many=True)
        return Response(serializer.data)


class UserStatsView(APIView):
    """Get detailed user statistics"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        
        # Get user's donations
        user_donations = FoodDonation.objects.filter(
            Q(restaurant__added_by=request.user) | Q(ngo__added_by=request.user)
        )
        
        # Calculate stats
        total_donations = user_donations.count()
        donations_this_month = user_donations.filter(
            created_at__gte=datetime.now() - timedelta(days=30)
        ).count()
        donations_this_week = user_donations.filter(
            created_at__gte=datetime.now() - timedelta(days=7)
        ).count()
        
        # Get recent achievements
        recent_achievements = Achievement.objects.filter(
            user=request.user
        ).order_by('-achieved_at')[:5]
        
        stats = {
            'profile': UserProfileSerializer(profile).data,
            'total_donations': total_donations,
            'donations_this_month': donations_this_month,
            'donations_this_week': donations_this_week,
            'recent_achievements': AchievementSerializer(recent_achievements, many=True).data,
            'next_level_points': (profile.level * 100) - profile.total_points,
            'progress_to_next_level': (profile.total_points % 100),
        }
        
        return Response(stats)


class AwardBadgeView(APIView):
    """Award a badge to a user (admin only)"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {'error': 'Only administrators can award badges'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        user_id = request.data.get('user_id')
        badge_id = request.data.get('badge_id')
        
        try:
            user = User.objects.get(id=user_id)
            badge = Badge.objects.get(id=badge_id)
            profile, created = UserProfile.objects.get_or_create(user=user)
            
            # Add badge
            profile.badges.add(badge)
            profile.add_points(badge.points)
            
            # Create achievement
            Achievement.objects.create(
                user=user,
                badge=badge,
                title=f"Earned {badge.name}",
                description=badge.description,
                points_earned=badge.points
            )
            
            return Response({
                'message': f'Badge "{badge.name}" awarded to {user.username}',
                'points_earned': badge.points
            })
        except User.DoesNotExist:
            return Response(
                {'error': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Badge.DoesNotExist:
            return Response(
                {'error': 'Badge not found'},
                status=status.HTTP_404_NOT_FOUND
            )
