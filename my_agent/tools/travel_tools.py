
def search_flights(destination: str, date: str) -> dict:
    """
    Recherche des vols disponibles vers une destination.
    
    Args:
        destination: La ville de destination (ex: 'Paris')
        date: La date de départ au format JJ/MM/AAAA
    
    Returns:
        dict avec les vols disponibles et leurs prix
    """
    try:
        # Simulation d'une API de vols
        flights = {
            "destination": destination,
            "date": date,
            "options": [
                {"compagnie": "Air France", "prix": 250, "duree": "2h30"},
                {"compagnie": "EasyJet", "prix": 120, "duree": "2h45"},
                {"compagnie": "Transavia", "prix": 95, "duree": "3h00"},
            ]
        }
        return flights
    except Exception as e:
        return {"error": f"Erreur lors de la recherche de vols: {str(e)}"}


def search_hotels(city: str, budget: int, nights: int) -> dict:
    """
    Recherche des hôtels disponibles dans une ville selon un budget.
    
    Args:
        city: La ville où chercher un hôtel
        budget: Budget maximum par nuit en euros
        nights: Nombre de nuits
    
    Returns:
        dict avec les hôtels disponibles
    """
    try:
        hotels = {
            "city": city,
            "nights": nights,
            "options": [
                {"nom": "Hôtel Lumière", "prix_nuit": min(budget, 150), "etoiles": 3, "note": 8.5},
                {"nom": "Auberge du Centre", "prix_nuit": min(budget // 2, 60), "etoiles": 2, "note": 7.8},
                {"nom": f"Grand Hôtel {city}", "prix_nuit": min(budget, 200), "etoiles": 4, "note": 9.1},
            ]
        }
        return hotels
    except Exception as e:
        return {"error": f"Erreur lors de la recherche d'hôtels: {str(e)}"}


def get_activities(city: str, interests: str) -> dict:
    """
    Récupère les activités recommandées dans une ville selon les centres d'intérêt.
    
    Args:
        city: La ville où chercher des activités
        interests: Les centres d'intérêt (ex: 'musées, gastronomie, nature')
    
    Returns:
        dict avec la liste des activités recommandées
    """
    try:
        activities = {
            "city": city,
            "interests": interests,
            "activities": [
                {"nom": f"Visite du centre historique de {city}", "prix": 0, "duree": "2h"},
                {"nom": "Tour gastronomique local", "prix": 45, "duree": "3h"},
                {"nom": "Musée des Beaux-Arts", "prix": 12, "duree": "2h"},
                {"nom": "Excursion en nature", "prix": 30, "duree": "1 journée"},
            ]
        }
        return activities
    except Exception as e:
        return {"error": f"Erreur lors de la recherche d'activités: {str(e)}"}


def calculate_budget(flight_price: int, hotel_price_per_night: int, nights: int, activities_budget: int) -> dict:
    """
    Calcule le budget total d'un voyage.
    
    Args:
        flight_price: Prix du vol aller-retour en euros
        hotel_price_per_night: Prix de l'hôtel par nuit en euros
        nights: Nombre de nuits
        activities_budget: Budget estimé pour les activités en euros
    
    Returns:
        dict avec le détail et le total du budget
    """
    try:
        hotel_total = hotel_price_per_night * nights
        total = flight_price + hotel_total + activities_budget
        return {
            "detail": {
                "vols": flight_price,
                "hôtel": f"{hotel_price_per_night}€ x {nights} nuits = {hotel_total}€",
                "activités": activities_budget,
            },
            "total": total,
            "conseil": "Budget raisonnable ✓" if total < 1000 else "Voyage un peu chargé, vérifiez vos priorités"
        }
    except Exception as e:
        return {"error": f"Erreur calcul budget: {str(e)}"}