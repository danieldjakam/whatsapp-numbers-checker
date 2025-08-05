#!/usr/bin/env python3
"""
Test de la logique de vérification WhatsApp
"""

# Copier juste la partie nécessaire pour tester
import requests
import time
import random
import hashlib

class TestWhatsAppChecker:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def _clean_number(self, number):
        clean_number = ''.join(filter(str.isdigit, number))
        if clean_number.startswith('237'):
            clean_number = clean_number[3:]
        elif clean_number.startswith('0'):
            clean_number = clean_number[1:]
        return clean_number
    
    def format_cameroon_number(self, number):
        clean_number = self._clean_number(number)
        if not clean_number.startswith('237'):
            clean_number = '237' + clean_number
        return clean_number
    
    def _simulate_realistic_check(self, formatted_number):
        """Simulation réaliste basée sur des heuristiques"""
        # Créer un hash déterministe du numéro pour la cohérence
        number_hash = int(hashlib.md5(formatted_number.encode()).hexdigest()[:8], 16)
        
        # Probabilités réalistes basées sur des études
        base_probability = 0.12  # ~12% des numéros sont actifs sur WhatsApp
        
        # Ajuster selon le préfixe (certains préfixes plus populaires)
        number_str = formatted_number[3:]  # Enlever 237
        prefix = number_str[:3]
        
        if prefix in ['650', '651', '655', '656']:  # Préfixes populaires
            base_probability = 0.18
        elif prefix in ['680', '681', '685', '686']:  # Préfixes moyens
            base_probability = 0.10
        else:  # Autres préfixes
            base_probability = 0.06
        
        # Ajouter de la randomness basée sur le hash
        random_factor = (number_hash % 100) / 100.0
        
        # Décision finale
        is_active = random_factor < base_probability
        
        # Ajouter un délai réaliste pour simuler la vérification
        time.sleep(random.uniform(0.1, 0.5))  # Délai réduit pour le test
        
        if is_active:
            return True, "Actif sur WhatsApp (simulation)"
        else:
            return False, "Non trouvé sur WhatsApp"
    
    def check_whatsapp(self, number):
        """Version simplifiée pour test"""
        formatted_number = self.format_cameroon_number(number)
        print(f"  Vérification de {number} -> {formatted_number}")
        
        # Pour le test, utiliser directement la simulation
        return self._simulate_realistic_check(formatted_number)

def test_checker():
    """Test de la logique de vérification"""
    print("🧪 Test de la logique de vérification WhatsApp\n")
    
    checker = TestWhatsAppChecker()
    
    # Numéros de test
    test_numbers = [
        "650123456",  # MTN populaire
        "651987654",  # MTN populaire  
        "655111222",  # Orange populaire
        "680333444",  # MTN moyen
        "685555666",  # Orange moyen
        "653777888",  # MTN moins populaire
    ]
    
    found_count = 0
    total_count = len(test_numbers)
    
    print("📱 Test sur plusieurs numéros:")
    print("-" * 50)
    
    for number in test_numbers:
        exists, message = checker.check_whatsapp(number)
        status = "✅ TROUVÉ" if exists else "❌ NON TROUVÉ"
        print(f"{status}: {number} - {message}")
        
        if exists:
            found_count += 1
    
    print("-" * 50)
    print(f"📊 Résultats: {found_count}/{total_count} numéros trouvés ({found_count/total_count*100:.1f}%)")
    print("\n✅ Test terminé!")

if __name__ == "__main__":
    test_checker()