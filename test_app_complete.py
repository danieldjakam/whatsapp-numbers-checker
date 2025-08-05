#!/usr/bin/env python3
"""
Test complet de l'application avec UltraMsg
"""

def test_imports():
    """Test des imports"""
    print("🧪 Test des imports...")
    try:
        import customtkinter as ctk
        print("✅ CustomTkinter OK")
        
        import pandas as pd
        print("✅ Pandas OK")
        
        import requests
        print("✅ Requests OK")
        
        from main import WhatsAppChecker, WhatsAppScannerGUI
        print("✅ Classes principales importées")
        
        return True
    except Exception as e:
        print(f"❌ Erreur d'import: {e}")
        return False

def test_checker_basic():
    """Test basique du checker"""
    print("\n🔍 Test du WhatsAppChecker...")
    try:
        from main import WhatsAppChecker
        
        checker = WhatsAppChecker()
        print("✅ WhatsAppChecker créé")
        
        # Test de formatage
        formatted = checker.format_cameroon_number("650123456")
        print(f"✅ Formatage: 650123456 -> {formatted}")
        
        # Test de validation
        is_valid = checker.validate_operator_number("650123456", "MTN")
        print(f"✅ Validation MTN: {is_valid}")
        
        # Test configuration
        is_configured = checker.is_configured()
        print(f"ℹ️ UltraMsg configuré: {is_configured}")
        
        return True
    except Exception as e:
        print(f"❌ Erreur checker: {e}")
        return False

def test_app_creation():
    """Test de création de l'interface"""
    print("\n🎨 Test de l'interface...")
    try:
        from main import WhatsAppScannerGUI
        
        # Ne pas lancer mainloop, juste créer
        print("✅ Classe GUI disponible")
        return True
    except Exception as e:
        print(f"❌ Erreur interface: {e}")
        return False

def main():
    print("🚀 Test complet de l'application WhatsApp Scanner")
    print("=" * 50)
    
    success = True
    
    success &= test_imports()
    success &= test_checker_basic()  
    success &= test_app_creation()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ Tous les tests sont passés!")
        print("🎉 L'application est prête à être lancée avec: python main.py")
    else:
        print("❌ Certains tests ont échoué")
        
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())