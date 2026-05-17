from django.shortcuts import render
from .models import BmiRecord  # Importeer het model om data op te kunnen slaan


def bereken_bmi(request):
    context = {}

    if request.method == 'POST':
        # 1. Input ophalen uit het formulier (stap 1a: minstens 2 variabelen)
        gewicht = float(request.POST.get('gewicht'))
        lengte = float(request.POST.get('lengte'))

        # 2. De logica uitvoeren (stap 2: de Python script)
        bmi = round(gewicht / (lengte ** 2), 2)

        if bmi < 18.5:
            categorie = "Ondergewicht"
        elif 18.5 <= bmi < 25:
            categorie = "Gezond gewicht"
        elif 25 <= bmi < 30:
            categorie = "Overgewicht"
        else:
            categorie = "Obesitas"

        # 3. Opslaan in de database (onderdeel van stap 8)
        # Hier gebruik ik het geïmporteerde model BmiRecord
        BmiRecord.objects.create(
            gewicht=gewicht,
            lengte=lengte,
            bmi_waarde=bmi,
            categorie=categorie
        )

        # 4. Resultaten voorbereiden voor de Template (stap 1b: minstens 2 outputs)
        context = {
            'bmi_resultaat': bmi,
            'categorie_resultaat': categorie,
            'gewicht': gewicht,
            'lengte': lengte
        }

    # De View vertelt Django welk template getoond moet worden (stap 6)
    return render(request, 'bmi_app/index.html', context)