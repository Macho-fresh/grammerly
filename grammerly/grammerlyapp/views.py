from django.shortcuts import render
from .models import Markdown
import markdown
import language_tool_python
from .serializer import GrammarSerializer
from rest_framework import generics
from rest_framework.response import Response
import json

class GrammarcheckView(generics.CreateAPIView):
    serializer_class = GrammarSerializer
    queryset = Markdown.objects.all()
    
    def create(self, request, *args, **kwargs):
        uploaded_file = request.FILES.get('file')

        # read_file = uploaded_file.read().decode('utf-8')
        # print(read_file)
        # file_to_read = str(uploaded_file)
        # file_format = file_to_read.split('.')[1]

        if uploaded_file.name.endswith('.md'):
            read_file = uploaded_file.read().decode('utf-8')
            tool = language_tool_python.LanguageTool('en-US')
            matches = tool.check(read_file)
            # print(matches)

            errors = []
            

            for match in matches:
                error = match.context
                errors.append(error)
                Suggestions = match.replacements
                errors.append(Suggestions)
            
        

            serializer = self.get_serializer(data=request.data)
            
            serializer.is_valid(raise_exception=True)
            instance = serializer.save()
            instance.content = read_file
            instance.errors = errors
            instance.save()

            # Markdown.objects.create(content=for_db)
                
            return Response({
                'errors': errors,
                "total_errors": len(errors)
            })

        
def display(request, id):
    obj = Markdown.objects.get(id=id)  
    
    html_output = obj.content
    # output = str(html_output).replace('[','').replace(']','')
    final_output = markdown.markdown(html_output)

    context = {
        'html': final_output,
        'errors': obj.errors
    }

    # print(markdown.markdown('##Hello'))

    return render(request, 'index.html', context)     