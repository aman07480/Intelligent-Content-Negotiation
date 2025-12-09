from rest_framework.renderers import JSONRenderer
from rest_framework.renderers import BaseRenderer
import csv
import io
import json

class CSVRenderer(BaseRenderer):
    media_type = 'text/csv'
    format = 'csv'

    def render(self, data, media_type=None, renderer_context=None):
        if not data:
            return ""

        output = io.StringIO()
        writer = csv.writer(output)

        if isinstance(data, list):
            headers = data[0].keys()
            writer.writerow(headers)
            for row in data:
                writer.writerow(row.values())
        else:
            writer.writerow(data.keys())
            writer.writerow(data.values())

        return output.getvalue()


class ProtoBufRenderer(BaseRenderer):
    media_type = 'application/x-protobuf'
    format = 'protobuf'

    def render(self, data, media_type=None, renderer_context=None):
        # Simulated protobuf (compressed JSON)
        return json.dumps(data).encode("utf-8")
