from rest_framework.views import APIView
from rest_framework.response import Response
from random import sample

from .models import Testimonial
from .serializers import TestimonialSerializer

class RandomTestimonialAPIView(APIView):

    def get(self, request):
        ids = list(Testimonial.objects.values_list('id', flat=True))

        if len(ids) <= 4:
            testimonials = Testimonial.objects.all()
        else:
            random_ids = sample(ids, 4)
            testimonials = Testimonial.objects.filter(id__in=random_ids)

        serializer = TestimonialSerializer(testimonials, many=True)

        return Response(serializer.data)