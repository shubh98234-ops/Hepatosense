from django import forms

class LiverScreenerForm(forms.Form):
    age = forms.IntegerField(label="Age (years)")
    ast = forms.FloatField(label="AST (U/L)")
    alt = forms.FloatField(label="ALT (U/L)")
    platelets = forms.FloatField(label="Platelet Count (×10⁹/L)")
    bmi = forms.FloatField(label="BMI (optional)", required=False)

    diabetes = forms.ChoiceField(
        choices=[('No', 'No'), ('Yes', 'Yes')],
        label="Diabetes",
        required=False
    )

    alcohol_use = forms.ChoiceField(
        choices=[('No', 'No'), ('Yes', 'Yes')],
        label="Alcohol Use",
        required=False
    )

    medications = forms.CharField(
        label="Current Medications (optional)",
        required=False,
        widget=forms.Textarea(attrs={'rows': 2})
    )
