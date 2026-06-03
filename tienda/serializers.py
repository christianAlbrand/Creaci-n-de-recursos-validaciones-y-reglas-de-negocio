from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = '__all__'

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )
        return value

    def validate_description(self, value):
        palabras_prohibidas = [
            "gratis",
            "ilegal",
            "prohibido"
        ]

        texto = value.lower()

        for palabra in palabras_prohibidas:
            if palabra in texto:
                raise serializers.ValidationError(
                    f"La descripción contiene una palabra prohibida: '{palabra}'."
                )

        return value

    def validate(self, data):

        if data["price"] <= 0:
            raise serializers.ValidationError({
                "price": "El precio debe ser mayor que 0."
            })

        if data["stock"] < 0:
            raise serializers.ValidationError({
                "stock": "El stock no puede ser negativo."
            })

        name = data.get("name")
        category = data.get("category")

        if Product.objects.filter(
            name__iexact=name,
            category__iexact=category
        ).exists():

            raise serializers.ValidationError({
                "name": "Ya existe un producto con ese nombre en esta categoría."
            })

        return data