from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_api_key.permissions import HasAPIKey
from .permissions import IsEditor

class EditorOnlyView(APIView):
    authentication_classes = []  # or include other auths if needed
    permission_classes = [HasAPIKey, IsEditor]

    def get(self, request):
        return Response({"message": "Access granted to Editor only."})
