from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Genre, Book, Cart, Order, UserProfile

# Register your models here.
# Unregister default User admin
admin.site.unregister(User)

# Custom User Admin
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'get_shipping_address', 'get_mobile_number')
    
    def get_shipping_address(self, obj):
        return obj.userprofile.shipping_address
    get_shipping_address.short_description = 'Shipping Address'
    
    def get_mobile_number(self, obj):
        return obj.userprofile.mobile_number
    get_mobile_number.short_description = 'Mobile Number'

admin.site.register(User, CustomUserAdmin)

# Genre Admin
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'book_count')
    
    def book_count(self, obj):
        return obj.book_set.count()
    book_count.short_description = 'Books'

# Book Admin
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'price', 'stock')
    list_filter = ('genre',)
    search_fields = ('title', 'author')

# Cart Admin
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'quantity', 'total_price')
    
    def total_price(self, obj):
        return f"${obj.total_price()}"
    total_price.short_description = 'Total'

# Order Admin
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'created_at', 'is_completed')
    list_filter = ('is_completed',)

admin.site.register(Genre, GenreAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(Cart, CartAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(UserProfile)