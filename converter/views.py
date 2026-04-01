from django.shortcuts import render

def home(request):
    result = None

    if request.method == "POST":
        temp = float(request.POST.get("temperature"))
        unit = request.POST.get("unit")

        if unit == "celsius":
            result = (temp * 9/5) + 32
            result = f"{result:.2f} °F"
        elif unit == "fahrenheit":
            result = (temp - 32) * 5/9
            result = f"{result:.2f} °C"

    return render(request, "form.html", {"result": result})