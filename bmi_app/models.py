from django.db import models

class BmiRecord(models.Model):
    # Input variabelen
    gewicht = models.FloatField()
    lengte = models.FloatField()
    # Output resultaten
    bmi_waarde = models.FloatField()
    categorie = models.CharField(max_length=50)
    datum = models.DateTimeField(auto_now_add=True) # Optioneel: om te zien wanneer de berekening is gedaan

    def __str__(self):
        return f"BMI: {self.bmi_waarde} op {self.datum}"