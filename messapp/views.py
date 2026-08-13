from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from .models import Student, FoodMenu, Admin, FoodSelection
from django.utils import timezone

# Create your views here.
def index(request):
    return render(request,'index.html')

def student_home(request):

    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("login")

    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return redirect("login")

    return render(
        request,
        "student_home.html",
        {
            "student": student
        }
    ) 

def login(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        # Find student using email
        try:
            student = Student.objects.get(email=email)

        except Student.DoesNotExist:
            messages.error(request, "Invalid email or password.")
            return redirect("login")

        # Check password
        if check_password(password, student.password):

            # Login successful
            request.session["student_id"] = student.id
            request.session["student_name"] = student.firstname

            # Store register number in session
            request.session["register_number"] = student.register_number

            return redirect("student_home")

        # Wrong password
        messages.error(request, "Invalid email or password.")
        return redirect("login")

    return render(request, "login.html")




def register(request):

    if request.method == "POST":

        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        email = request.POST.get("email")
        phone_number = request.POST.get("phone_number")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check passwords
        if password != confirm_password:
            return render(
                request,
                "register.html",
                {"error": "Passwords do not match"}
            )

        # Check email
        if Student.objects.filter(email=email).exists():
            return render(
                request,
                "register.html",
                {"error": "Email already registered"}
            )

        # Create student
        Student.objects.create(
            firstname=firstname,
            lastname=lastname,
            email=email,
            phone_number=phone_number,
            password=make_password(password)
        )

        return redirect("login")

    return render(request, "register.html")


def add_menu(request):

    if request.method == "POST":

        menu_date = request.POST.get("menu_date")

        breakfast = request.POST.getlist("breakfast[]")
        lunch = request.POST.getlist("lunch[]")
        dinner = request.POST.getlist("dinner[]")

        # Save breakfast
        for item in breakfast:
            if item.strip():
                FoodMenu.objects.create(
                    menu_date=menu_date,
                    meal_type="breakfast",
                    food_item=item
                )

        # Save lunch
        for item in lunch:
            if item.strip():
                FoodMenu.objects.create(
                    menu_date=menu_date,
                    meal_type="lunch",
                    food_item=item
                )

        # Save dinner
        for item in dinner:
            if item.strip():
                FoodMenu.objects.create(
                    menu_date=menu_date,
                    meal_type="dinner",
                    food_item=item
                )

        return redirect("index")

    return render(request, "add_menu.html")


def select_food(request):

    # Today's date
    today = timezone.localdate()

    # Get logged-in student from session
    student_id = request.session.get("student_id")

    if not student_id:
        messages.error(request, "Please login first.")
        return redirect("login")

    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        messages.error(request, "Student not found.")
        return redirect("login")

    # Get today's menu
    breakfast = FoodMenu.objects.filter(
        menu_date=today,
        meal_type="breakfast"
    )

    lunch = FoodMenu.objects.filter(
        menu_date=today,
        meal_type="lunch"
    )

    dinner = FoodMenu.objects.filter(
        menu_date=today,
        meal_type="dinner"
    )

    if request.method == "POST":

        selected_breakfast = request.POST.get("breakfast")
        selected_lunch = request.POST.get("lunch")
        selected_dinner = request.POST.get("dinner")

        # Get FoodMenu objects
        breakfast_item = FoodMenu.objects.get(id=selected_breakfast)
        lunch_item = FoodMenu.objects.get(id=selected_lunch)
        dinner_item = FoodMenu.objects.get(id=selected_dinner)

        # Save student's food selection
        FoodSelection.objects.create(
            student=student,
            date=today,
            breakfast=breakfast_item,
            lunch=lunch_item,
            dinner=dinner_item
        )

        messages.success(
            request,
            "Your food selection has been saved successfully."
        )

        return redirect("student_home")

    return render(
        request,
        "select_food.html",
        {
            "student": student,
            "breakfast": breakfast,
            "lunch": lunch,
            "dinner": dinner,
            "today": today,
        }
    )

    return render(
        request,
        "select_food.html",
        {
            "student": student,
            "breakfast": breakfast,
            "lunch": lunch,
            "dinner": dinner,
            "today": today,
        }
    )


def admin_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            admin = Admin.objects.get(
                username=username,
                password=password
            )

            # Login successful
            request.session["admin_id"] = admin.id
            request.session["admin_username"] = admin.username

            return redirect("admin_home")

        except Admin.DoesNotExist:

            messages.error(
                request,
                "Invalid username or password."
            )

            return redirect("admin_login")

    return render(request, "admin_login.html")


def student_logout(request):
    # Remove student session
    request.session.flush()

    return redirect("index")


def admin_logout(request):
    # Remove admin session
    request.session.flush()

    return redirect("index")

def admin_home(request):
    return render(request,"admin_home.html")

def mess_details(request):

    selections = FoodSelection.objects.select_related(
        "student",
        "breakfast",
        "lunch",
        "dinner"
    ).all().order_by("-date")

    return render(
        request,
        "mess_details.html",
        {
            "selections": selections
        }
    )


def mess_filter(request):

    register_number = request.GET.get("register_number", "").strip()
    full_name = request.GET.get("full_name", "").strip()

    selections = FoodSelection.objects.select_related(
        "student",
        "breakfast",
        "lunch",
        "dinner"
    ).all().order_by("-date")

    # Filter by register number
    if register_number:
        selections = selections.filter(
            student__register_number__icontains=register_number
        )

    # Filter by full name
    if full_name:
        selections = selections.filter(
            student__firstname__icontains=full_name
        ) | selections.filter(
            student__lastname__icontains=full_name
        )

    return render(
        request,
        "mess_details.html",
        {
            "selections": selections,
            "register_number": register_number,
            "full_name": full_name,
        }
    )
def student_details(request):

    # Check whether student is logged in
    register_number = request.session.get("register_number")

    if not register_number:
        messages.error(request, "Please login first.")
        return redirect("login")

    try:
        student = Student.objects.get(
            register_number=register_number
        )
    except Student.DoesNotExist:
        messages.error(request, "Student not found.")
        return redirect("login")

    # Get this student's food selections
    selections = FoodSelection.objects.filter(
        student=student
    ).order_by("-date")

    return render(
        request,
        "student_details.html",
        {
            "student": student,
            "selections": selections,
        }
    )