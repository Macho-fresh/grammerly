from .models import Markdown
from rest_framework import serializers

class GrammarSerializer(serializers.ModelSerializer):

    class Meta:
        model = Markdown
        fields = ['title', 'file', 'content', "errors"]

    # def create(self, validated_data):
    #     file = validated_data['file']
    #     return file