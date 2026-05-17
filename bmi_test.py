# Stap 2: De formule in een Python script

def bereken_bmi_en_categorie(gewicht, lengte):
    # Formule voor BMI
    bmi = gewicht / (lengte ** 2)

    # Logica voor de categorie (Output 2)
    if bmi < 18.5:
        categorie = "Ondergewicht"
    elif 18.5 <= bmi < 25:
        categorie = "Gezond gewicht"
    elif 25 <= bmi < 30:
        categorie = "Overgewicht"
    else:
        categorie = "Obesitas"

    return round(bmi, 2), categorie


# Stap 3: Testen van de formule
if __name__ == "__main__":
    print("--- BMI Calculator Test ---")

    # Input variabelen (minimaal 2)
    test_gewicht = float(input("Voer gewicht in kg in: "))
    test_lengte = float(input("Voer lengte in meters in (bijv. 1.80): "))

    # Resultaten (minimaal 2)
    bmi_resultaat, categorie_resultaat = bereken_bmi_en_categorie(test_gewicht, test_lengte)

    print(f"\nResultaat 1 (BMI): {bmi_resultaat}")
    print(f"Resultaat 2 (Categorie): {categorie_resultaat}")