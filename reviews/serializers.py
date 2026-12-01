from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            'id',
            'reviewer',
            'reviewee',
            'project',
            'rating',
            'comment',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'reviewer',
            'created_at'
        ]

        def validate(self, data):
            project = data.get('project')
            reviewee = data.get('reviewee')
            reviewer = self.context['request'].user

            if project.status != 'COMPLETED':
                raise serializers.ValidationError(
                    "You can only review a completed project."
                )

            is_client = project.client == reviewer

            is_freelancer = project.proposals.filter(
                freelancer=reviewer,
                status='ACCEPTED'
            ).exists()

            if not is_client and not is_freelancer:
                raise serializers.ValidationError(
                    "You did not participate in this project."
                )

            accepted_proposal = project.proposals.filter(
                status='ACCEPTED'
            ).first()

            if not accepted_proposal:
                raise serializers.ValidationError(
                    "This project has no accepted freelancer."
                )

            freelancer = accepted_proposal.freelancer

            if reviewer == project.client:
                expected_reviewee = freelancer
            else:
                expected_reviewee = project.client

            if reviewee != expected_reviewee:
                raise serializers.ValidationError(
                    "You can only review the other project participant."
                )

            if not 1 <= data.get('rating', 0) <= 5:
                raise serializers.ValidationError(
                    "Rating must be between 1 and 5."
                )

            return data