from rest_framework import serializers
from .models import Category, Subcategory, Product


class SubcategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Subcategory
        fields = ('id', 'name', 'slug', 'image')


class CategorySerializer(serializers.ModelSerializer):
    subcategories = SubcategorySerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ('id', 'name', 'slug', 'image', 'subcategories')


class ProductSerializer(serializers.ModelSerializer):
    category = serializers.SerializerMethodField()
    subcategory = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            'id', 'name', 'slug',
            'category', 'subcategory',
            'price', 'images',
        )

    def get_category(self, obj):
        cat = obj.subcategory.category
        return {'id': cat.id, 'name': cat.name, 'slug': cat.slug}

    def get_subcategory(self, obj):
        sub = obj.subcategory
        return {'id': sub.id, 'name': sub.name, 'slug': sub.slug}

    def get_images(self, obj):
        request = self.context.get('request')

        def build_url(field):
            if field and request:
                return request.build_absolute_uri(field.url)
            return None

        return {
            'small': build_url(obj.image_small),
            'medium': build_url(obj.image_medium),
            'large': build_url(obj.image_large),
        }
