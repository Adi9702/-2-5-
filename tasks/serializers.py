from rest_framework import serializers
from .models import Project, Task

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'title', 'created_at']


class ProjectDetailSerializer(serializers.ModelSerializer):
    tasks_count = serializers.IntegerField(source='tasks.count', read_only=True)
    done_tasks_count = serializers.IntegerField(source='tasks.filter(is_done=True).count', read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'title', 'created_at', 'tasks_count', 'done_tasks_count']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title must be at least 3 characters")
        return value

    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Priority must be between 1 and 5")
        return value

    def validate_description(self, value):
        if value and len(value) > 500:
            raise serializers.ValidationError("Description max 500 chars")
        return value

    def validate(self, data):
        if data.get('is_done') and not data.get('description'):
            raise serializers.ValidationError("Cannot mark done if description is empty")
        return data