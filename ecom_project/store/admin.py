from django.contrib import admin
from .models import (
    Address, Profile, Category, Brand, Product, ProductVariation, 
    Cart, CartItem, Order, Payment, Review, Wishlist, Coupon
)

# -------------------------
# Product Admin
# -------------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'brand', 'is_active')
    search_fields = ('name', 'category__name', 'brand__name')
    list_filter = ('is_active', 'category', 'brand')
    list_per_page = 25

# -------------------------
# Product Variation Admin
# -------------------------
@admin.register(ProductVariation)
class ProductVariationAdmin(admin.ModelAdmin):
    list_display = ('product', 'size', 'color', 'extra_price', 'stock')
    search_fields = ('product__name', 'size', 'color')
    list_filter = ('size', 'color')
    ordering = ('product',)
    list_per_page = 25

# -------------------------
# Cart Admin
# -------------------------
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user',)  # ✅ fixed
    search_fields = ('user__username',)

# -------------------------
# CartItem Admin
# -------------------------
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'variation', 'quantity')
    search_fields = ('cart__user__username', 'variation__product__name')
    ordering = ('cart',)

# -------------------------
# Order Admin
# -------------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'address', 'total_amount', 'status')
    search_fields = ('user__username', 'address__address_line')
    list_filter = ('status',)

# -------------------------
# Payment Admin
# -------------------------
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order', 'payment_method', 'amount', 'transaction_id', 'paid_at')
    search_fields = ('order__user__username',)
    list_filter = ('payment_method', 'transaction_id')
    ordering = ('-paid_at',)

# -------------------------
# Review Admin
# -------------------------
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rating')
    search_fields = ('product__name', 'user__username')
    list_filter = ('rating',)

# -------------------------
# Wishlist Admin
# -------------------------
@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'added_at')
    search_fields = ('user__username',)
    ordering = ('-added_at',)

# -------------------------
# Coupon Admin
# -------------------------
@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount_amount', 'valid_from', 'valid_to', 'is_active')
    search_fields = ('code',)
    list_filter = ('is_active',)
    ordering = ('-valid_from',)

# -------------------------
# Address Admin
# -------------------------
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'address_line', 'city', 'state', 'zip_code', 'country')
    search_fields = ('user__username', 'address_line', 'city', 'state', 'zip_code', 'country')
    list_filter = ('country', 'state', 'city')
    ordering = ('user',)

# -------------------------
# Profile Admin
# -------------------------
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone',)
    search_fields = ('user__username', 'phone')
    ordering = ('user',)

# -------------------------
# Category Admin
# -------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)

# -------------------------
# Brand Admin
# -------------------------
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name',)  # ✅ fixed
    search_fields = ('name',)
    ordering = ('name',)
