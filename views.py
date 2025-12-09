from rest_framework.views import APIView
from rest_framework.response import Response
from .negotiation import SmartContentNegotiation

class ProductView(APIView):
    content_negotiation_class = SmartContentNegotiation

    def get(self, request):
        data = [
            {"id": 1, "name": "Laptop", "price": 60000},
            {"id": 2, "name": "Mouse", "price": 500}
        ]
        return Response(data)
