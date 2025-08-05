#!/usr/bin/env python3
"""
Test de l'API UltraMsg (simulation)
"""

import json
import os
from datetime import datetime

# Simuler la configuration UltraMsg
def test_ultramsg_config():
    print("🧪 Test de la configuration UltraMsg\n")
    
    # Test de sauvegarde
    config = {
        "instance_id": "instance12345",
        "token": "test_token_abc123",
        "saved_at": datetime.now().isoformat()
    }
    
    config_file = "ultramsg_config.json"
    
    try:
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        print("✅ Configuration sauvegardée avec succès")
        
        # Test de chargement
        with open(config_file, 'r', encoding='utf-8') as f:
            loaded_config = json.load(f)
        
        print(f"📝 Configuration chargée:")
        print(f"   Instance ID: {loaded_config['instance_id']}")
        print(f"   Token: {loaded_config['token'][:10]}...{loaded_config['token'][-5:]}")
        print(f"   Sauvegardé le: {loaded_config['saved_at']}")
        
        # Nettoyer le fichier de test
        os.remove(config_file)
        print("🧹 Fichier de test nettoyé")
        
    except Exception as e:
        print(f"❌ Erreur: {e}")

def simulate_ultramsg_api():
    """Simule l'utilisation de l'API UltraMsg"""
    print("\n🌐 Simulation de l'API UltraMsg\n")
    
    test_numbers = [
        "237650123456",
        "237651987654", 
        "237655111222"
    ]
    
    for number in test_numbers:
        print(f"🔍 Vérification de {number}")
        
        # Simuler la réponse de l'API
        import random
        is_active = random.choice([True, False])
        
        if is_active:
            print(f"   ✅ ACTIF sur WhatsApp (UltraMsg)")
        else:
            print(f"   ❌ NON TROUVÉ sur WhatsApp")
        print()

if __name__ == "__main__":
    test_ultramsg_config()
    simulate_ultramsg_api()
    print("✅ Tests terminés!")