
from django.db import models
from django.contrib.auth.models import AbstractUser

class Customer(AbstractUser):
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    nationality = models.CharField(max_length=100, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    travel_preference = models.CharField(max_length=200, blank=True, null=True)

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='customer_set',
        blank=True,
        help_text='Groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='customer_set_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )

    def __str__(self):
        return self.username


# -------------------------------
# 2️⃣ Tour Package Model
# -------------------------------
class TourPackage(models.Model):
    package_id = models.CharField(max_length=50, unique=True, blank=True, null=True)
    name = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_days = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='tour_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# -------------------------------
# 3️⃣ Booking Model
# -------------------------------
class Booking(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)

#     customer = models.ForeignKey(
#     Customer,
#     on_delete=models.CASCADE,
#     null=True,  # temporarily allow NULL
# )
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    travel_date = models.DateField()
    # travel_date = models.DateField(null=True, blank=True)  # temporarily allow null
    number_of_people = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True)
    status = models.CharField(
        max_length=20,
        choices=(
            ('pending', 'Pending'),
            ('confirmed', 'Confirmed'),
            ('cancelled', 'Cancelled'),
        ),
        default='pending'
    )

    def save(self, *args, **kwargs):
        # Automatically calculate total price
        self.total_price = self.package.price * self.number_of_people
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer.username} - {self.package.name}"


# -------------------------------
# 4️⃣ Payment Model
# -------------------------------
class Payment(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    payment_number = models.CharField(max_length=50, blank=True, null=True)
    payment_method = models.CharField(max_length=50)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    transaction_id = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.transaction_id


# -------------------------------
# 5️⃣ Review Model
# -------------------------------
class Review(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    review_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.rating}"