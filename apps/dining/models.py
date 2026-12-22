from django.db import models


class MenuCategory(models.Model):
    """
    Categories for restaurant and garden cafe dishes.
    """
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.CharField(max_length=255, blank=True)
    icon = models.CharField(max_length=50, default="restaurant", help_text="Material symbol name, e.g. 'local_cafe', 'ramen_dining', 'local_bar'")
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Menu Category"
        verbose_name_plural = "Menu Categories"

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    """
    Dishes, beverages, and culinary specialties served at the resort.
    """
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, help_text="Ingredients and flavor notes")
    price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Price in NPR")
    
    # Dietary tags
    is_vegetarian = models.BooleanField(default=False)
    is_vegan = models.BooleanField(default=False)
    is_chef_special = models.BooleanField(default=False)
    is_spicy = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True, help_text="Currently in stock / available to order")
    
    image = models.ImageField(upload_to="dining/", blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category__display_order", "display_order", "name"]
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"

    def __str__(self):
        return f"{self.name} (NPR {self.price})"
