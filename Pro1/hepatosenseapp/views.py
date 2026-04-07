from django.shortcuts import render
from .forms import LiverScreenerForm
import math



def home(request):
    return render(request, 'main/home.html')



def about(request):
    return render(request, 'main/about.html')



def screener(request):
    result = None

    if request.method == "POST":
        form = LiverScreenerForm(request.POST)
        if form.is_valid():
            # Extract user inputs
            age = form.cleaned_data['age']
            ast = form.cleaned_data['ast']
            alt = form.cleaned_data['alt']
            platelets = form.cleaned_data['platelets']
            bmi = form.cleaned_data['bmi']
            diabetes = form.cleaned_data['diabetes']
            alcohol_use = form.cleaned_data['alcohol_use']
            meds = form.cleaned_data['medications']

            # --- FIB-4 and APRI calculations ---
            fib4 = (age * ast) / (platelets * math.sqrt(alt))
            apri = ((ast / 40) / platelets) * 100

            # --- Stage detection ---
            if fib4 < 1.3 and apri < 0.5:
                stage = "No significant fibrosis"
                advice = "Maintain healthy weight, avoid alcohol, repeat test in 6–12 months."
                color = "green"
            elif 1.3 <= fib4 < 2.67 or 0.5 <= apri < 1.0:
                stage = "Possible moderate fibrosis"
                advice = "Consult a hepatologist via telemedicine; manage comorbidities and diet."
                color = "yellow"
            else:
                stage = "Advanced fibrosis / cirrhosis"
                advice = "Urgent referral to specialist and further imaging or biopsy advised."
                color = "red"

            # --- Additional risk modifiers ---
            risk_factors = []
            if alcohol_use == "Yes":
                risk_factors.append("Alcohol use may accelerate fibrosis.")
            if diabetes == "Yes":
                risk_factors.append("Diabetes increases progression risk.")
            if bmi and bmi > 30:
                risk_factors.append("Obesity (BMI >30) is linked to fatty liver disease.")
            if meds:
                risk_factors.append("Review current medications for hepatotoxicity.")

            # --- Final result dictionary ---
            result = {
                'fib4': round(fib4, 2),
                'apri': round(apri, 2),
                'stage': stage,
                'advice': advice,
                'color': color,
                'risk_factors': risk_factors
            }

    else:
        form = LiverScreenerForm()

    return render(request, 'main/screener.html', {'form': form, 'result': result})


def predictor(request):
    return render(request, 'main/predictor.html')


def contact(request):
    return render(request, 'main/contact.html')


def search(request):
    query = request.GET.get('q', '')
    return render(request, 'main/search.html', {'query': query})
