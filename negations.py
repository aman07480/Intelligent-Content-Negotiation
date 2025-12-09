from rest_framework.negotiation import BaseContentNegotiation
from .renderers import CSVRenderer, ProtoBufRenderer
from rest_framework.renderers import JSONRenderer

class SmartContentNegotiation(BaseContentNegotiation):

    def select_renderer(self, request, renderers, format_suffix):
        accept = request.headers.get("Accept", "")

        # 1. Client Preference
        if "text/csv" in accept:
            return (CSVRenderer(), CSVRenderer.media_type)

        if "application/x-protobuf" in accept:
            return (ProtoBufRenderer(), ProtoBufRenderer.media_type)

        # 2. Detect slow network (custom header for demo)
        network = request.headers.get("X-NETWORK-SPEED", "fast")
        if network == "slow":
            return (ProtoBufRenderer(), ProtoBufRenderer.media_type)

        # 3. Payload size estimation
        payload_size = int(request.headers.get("X-PAYLOAD-SIZE", 0))
        if payload_size > 50000:   # > 50KB
            return (CSVRenderer(), CSVRenderer.media_type)

        # Default JSON
        return (JSONRenderer(), JSONRenderer.media_type)
