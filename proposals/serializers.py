from rest_framework import serializers
from .models import Proposal

class ProposalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proposal
        fields = [
            'id',
            'project',
            'freelancer',
            'cover_letter',
            'proposed_budget',
            'status',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'freelancer',
            'status',
            'created_at'
        ]

    def validate_project(self, project):
        request = self.context['request']

        if project.client == request.user:
            raise serializers.ValidationError(
                'You cannot submit a proposal on this project.'
            )

        if project.status != 'OPEN':
            raise serializers.ValidationError(
                'You can only apply to open projects.'
            )
        return project
