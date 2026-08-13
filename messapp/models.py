from django.db import models


class Student(models.Model):
    register_number = models.CharField(max_length=50, unique=True)
    firstname = models.CharField(max_length=250)
    lastname = models.CharField(max_length=250)
    email = models.EmailField(max_length=250, unique=True)
    phone_number = models.CharField(max_length=20)
    password = models.CharField(max_length=128)

    def __str__(self):
        return f"{self.register_number} - {self.firstname} {self.lastname}"

class FoodMenu(models.Model):

    MEAL_CHOICES = [
        ("breakfast", "Breakfast"),
        ("lunch", "Lunch"),
        ("dinner", "Dinner"),
    ]

    menu_date = models.DateField()

    meal_type = models.CharField(
        max_length=20,
        choices=MEAL_CHOICES
    )

    food_item = models.CharField(
        max_length=250
    )

    def __str__(self):
        return f"{self.menu_date} - {self.meal_type} - {self.food_item}"

class Admin(models.Model):
    username = models.CharField(max_length=250)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username

class FoodSelection(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    breakfast = models.ForeignKey(
        FoodMenu,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="breakfast_selections"
    )

    lunch = models.ForeignKey(
        FoodMenu,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lunch_selections"
    )

    dinner = models.ForeignKey(
        FoodMenu,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="dinner_selections"
    )

    def __str__(self):
        return f"{self.student} - {self.date}"


