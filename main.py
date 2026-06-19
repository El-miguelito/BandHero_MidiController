import pygame
import time
import os
from typing import Dict, List, Optional
from pathlib import Path

class BandHeroDrumController:
    """
    Contrôleur MIDI pour batterie Band Hero de PlayStation 3
    Convertit les inputs physiques en sons de batterie
    Compatible avec les contrôleurs connectés via USB
    """
    
    def __init__(self, samples_dir: str = "samples"):
        pygame.init()
        pygame.joystick.init()
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        
        self.joystick = None
        self.running = False
        self.samples_dir = Path(samples_dir)
        
        # Mapping des boutons de la batterie vers les noms de pads
        self.drum_mapping = {
            0: "snare",      # Rouge - Caisse claire
            1: "tom_high",   # Jaune - Tom alto
            2: "tom_low",    # Bleu - Tom basse
            3: "crash",      # Vert - Crash cymbal
            4: "kick",       # Pédale - Grosse caisse
            5: "hihat",      # Cymbale jaune
            6: "select",
            7: "start",
            8: "ps_button"
        }
        
        # Noms lisibles pour l'affichage
        self.drum_display_names = {
            "snare": "Caisse claire",
            "tom_high": "Tom alto",
            "tom_low": "Tom basse",
            "crash": "Crash cymbal",
            "kick": "Grosse caisse",
            "hihat": "Hi-hat",
            "select": "Select",
            "start": "Start",
            "ps_button": "PS Button"
        }
        
        # Stockage des samples audio
        self.sounds: Dict[str, pygame.mixer.Sound] = {}
        
        # Canaux dédiés pour permettre plusieurs sons simultanés
        pygame.mixer.set_num_channels(16)
        
        self.last_button_states = {}
        self.load_samples()
        self.play_sound("snare", velocity=0.5)  # Test initial du son de caisse claire
    
    def load_samples(self):
        """
        Charge les samples audio depuis le dossier samples/
        Formats supportés: WAV, OGG, MP3
        """
        print("\n🎵 Chargement des samples audio...")
        
        # Crée le dossier samples s'il n'existe pas
        if not self.samples_dir.exists():
            self.samples_dir.mkdir(parents=True, exist_ok=True)
            print(f"   ⚠️  Dossier '{self.samples_dir}' créé")
            print(f"   ℹ️  Ajoutez vos fichiers audio dans ce dossier")
        
        # Extensions audio supportées
        audio_extensions = ['.wav', '.ogg', '.mp3']
        
        # Charge chaque sample
        for drum_name in self.drum_mapping.values():
            if drum_name in ["select", "start", "ps_button"]:
                continue  # Skip les boutons non-musicaux
            
            # Cherche un fichier correspondant
            sample_loaded = False
            for ext in audio_extensions:
                sample_file = self.samples_dir / f"{drum_name}{ext}"
                if sample_file.exists():
                    try:
                        self.sounds[drum_name] = pygame.mixer.Sound(str(sample_file))
                        display_name = self.drum_display_names.get(drum_name, drum_name)
                        print(f"   ✅ {display_name}: {sample_file.name}")
                        sample_loaded = True
                        break
                    except Exception as e:
                        print(f"   ❌ Erreur lors du chargement de {sample_file.name}: {e}")
            
            if not sample_loaded and drum_name not in ["select", "start", "ps_button"]:
                display_name = self.drum_display_names.get(drum_name, drum_name)
                print(f"   ⚠️  {display_name}: aucun sample trouvé")
                # Génère un son de remplacement (beep simple)
                self.sounds[drum_name] = self.generate_placeholder_sound(drum_name)
        
        loaded_count = len(self.sounds)
        print(f"\n   📊 {loaded_count} sample(s) chargé(s)")
        
        if loaded_count == 0:
            print("\n   💡 CONSEIL: Ajoutez des fichiers audio dans le dossier 'samples/'")
            print("      Format attendu: snare.wav, kick.wav, tom_high.wav, etc.")
    
    def generate_placeholder_sound(self, drum_name: str) -> pygame.mixer.Sound:
        """
        Génère un son de remplacement simple pour les samples manquants
        """
        import numpy as np
        
        # Fréquences différentes selon le type de pad
        frequencies = {
            "kick": 60,       # Grosse caisse - grave
            "snare": 200,     # Caisse claire - aigu
            "tom_low": 100,   # Tom basse
            "tom_high": 150,  # Tom alto
            "hihat": 300,     # Hi-hat - très aigu
            "crash": 250      # Crash
        }
        
        freq = frequencies.get(drum_name, 150)
        duration = 0.3 if drum_name != "crash" else 0.8
        sample_rate = 44100
        
        # Génère une onde sinusoïdale avec décroissance
        t = np.linspace(0, duration, int(sample_rate * duration))
        wave = np.sin(2 * np.pi * freq * t)
        
        # Enveloppe ADSR simplifiée
        envelope = np.exp(-3 * t / duration)
        wave = wave * envelope
        
        # Convertit en format audio (16-bit)
        wave = (wave * 32767).astype(np.int16)
        
        # Crée un son stéréo
        stereo_wave = np.array([wave, wave]).T.copy(order='C')
        
        return pygame.mixer.Sound(stereo_wave)
    
    def play_sound(self, drum_name: str, velocity: float = 1.0):
        """
        Joue le son correspondant au pad
        
        Args:
            drum_name: Nom du pad (ex: "snare", "kick")
            velocity: Intensité du son (0.0 à 1.0)
        """
        if drum_name in self.sounds:
            sound = self.sounds[drum_name]
            sound.set_volume(velocity)
            sound.play()

        self.load_samples()
        
    def connect(self) -> bool:
        """
        Tente de se connecter au contrôleur
        Retourne True si la connexion est réussie
        """
        joystick_count = pygame.joystick.get_count()
        
        if joystick_count == 0:
            print("❌ Aucun contrôleur détecté. Veuillez connecter la batterie Band Hero.")
            return False
        
        # Affiche tous les contrôleurs disponibles
        print(f"\n🎮 {joystick_count} contrôleur(s) détecté(s):")
        for i in range(joystick_count):
            joy = pygame.joystick.Joystick(i)
            joy.init()
            print(f"  [{i}] {joy.get_name()}")
            
        # Utilise le premier contrôleur par défaut
        self.joystick = pygame.joystick.Joystick(0)
        self.joystick.init()
        
        print(f"\n✅ Connecté à: {self.joystick.get_name()}")
        print(f"   Nombre de boutons: {self.joystick.get_numbuttons()}")
        print(f"   Nombre d'axes: {self.joystick.get_numaxes()}")
        print(f"   Nombre de hats: {self.joystick.get_numhats()}")
        
        # Initialise l'état des boutons
        for i in range(self.joystick.get_numbuttons()):
            self.last_button_states[i] = False
            
        return True
    
    def display_controller_info(self):
        """Affiche les informations détaillées du contrôleur"""
        if not self.joystick:
            print("❌ Aucun contrôleur connecté")
            return
            
        print("\n" + "="*60)
        print("📊 INFORMATIONS DU CONTRÔLEUR")
        print("="*60)
        print(f"Nom: {self.joystick.get_name()}")
        print(f"GUID: {self.joystick.get_guid()}")
        print(f"ID: {self.joystick.get_id()}")
        print(f"Nombre de boutons: {self.joystick.get_numbuttons()}")
        print(f"Nombre d'axes: {self.joystick.get_numaxes()}")
        print(f"Nombre de hats: {self.joystick.get_numhats()}")
        print("="*60)
        
        # Affiche le mapping des pads
        print("\n🎹 MAPPING DES PADS:")
        for button_id, drum_name in self.drum_mapping.items():
            if button_id < self.joystick.get_numbuttons():
                display_name = self.drum_display_names.get(drum_name, drum_name)
                has_sound = "🔊" if drum_name in self.sounds else "🔇"
                print(f"   Bouton {button_id}: {display_name} {has_sound}")
        print("")
    
    def process_events(self):
        """
        Traite les événements pygame et joue les sons correspondants
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            # Détection des boutons pressés - JOUE LE SON
            elif event.type == pygame.JOYBUTTONDOWN:
                drum_name = self.drum_mapping.get(event.button, None)
                
                if drum_name:
                    display_name = self.drum_display_names.get(drum_name, drum_name)
                    
                    # Joue le son si disponible
                    if drum_name in self.sounds:
                        self.play_sound(drum_name)
                        print(f"🥁 {display_name} 🔊")
                    else:
                        print(f"🥁 {display_name} (pas de son)")
                else:
                    print(f"🎮 Bouton {event.button} (non mappé)")
                
            # Détection des boutons relâchés (optionnel pour debug)
            elif event.type == pygame.JOYBUTTONUP:
                pass  # On ne fait rien au relâchement pour un comportement naturel
                    
            # Détection des mouvements d'axes (sticks analogiques si présents)
            elif event.type == pygame.JOYAXISMOTION:
                if abs(event.value) > 0.5:  # Seuil pour éviter les petites fluctuations
                    print(f"↔️  AXE {event.axis}: {event.value:.2f}")
                    
            # Détection des mouvements de hat (D-pad)
            elif event.type == pygame.JOYHATMOTION:
                if event.value != (0, 0):
                    print(f"🎯 HAT {event.hat}: {event.value}")
    
    def display_current_state(self):
        """
        Affiche l'état actuel de tous les boutons et axes
        Utile pour le debugging
        """
        if not self.joystick:
            return
            
        print("\n" + "-"*60)
        print("📊 ÉTAT ACTUEL DU CONTRÔLEUR")
        print("-"*60)
        
        # État des boutons
        print("Boutons:")
        for i in range(self.joystick.get_numbuttons()):
            state = self.joystick.get_button(i)
            if state:
                button_name = self.drum_mapping.get(i, f"Bouton {i}")
                print(f"  [✓] {button_name}")
        
        # État des axes
        print("\nAxes:")
        for i in range(self.joystick.get_numaxes()):
            value = self.joystick.get_axis(i)
            if abs(value) > 0.1:
                print(f"  Axe {i}: {value:.2f}")
        
        # État des hats
        print("\nHats:")
        for i in range(self.joystick.get_numhats()):
            value = self.joystick.get_hat(i)
            if value != (0, 0):
                print(f"  Hat {i}: {value}")
        
        print("-"*60)
    
    def run(self):
        """
        Boucle principale pour écouter les inputs et jouer les sons
        """
        if not self.connect():
            return
        
        self.display_controller_info()
        
        print("\n🎵 MODE CONTRÔLEUR MIDI ACTIVÉ")
        print("   Frappez les pads pour jouer des sons")
        print("   Appuyez sur Ctrl+C pour arrêter\n")
        print("="*60 + "\n")
        
        self.running = True
        clock = pygame.time.Clock()
        
        try:
            while self.running:
                self.process_events()
                
                # Limite à 120 FPS pour une meilleure réactivité audio
                clock.tick(120)
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Arrêt demandé par l'utilisateur")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Nettoie les ressources"""
        print("\n🧹 Nettoyage...")
        
        # Arrête tous les sons en cours
        pygame.mixer.stop()
        
        if self.joystick:
            self.joystick.quit()
        pygame.joystick.quit()
        pygame.mixer.quit()
        pygame.quit()
        print("✅ Application fermée proprement")


def main():
    """Point d'entrée principal de l'application"""
    print("\n" + "="*60)
    print("🎹 BAND HERO DRUM CONTROLLER - MODE MIDI")
    print("="*60)
    print("Contrôleur MIDI pour batterie Band Hero (PlayStation 3)")
    print("Convertit les inputs physiques en sons audio")
    print("="*60)
    
    controller = BandHeroDrumController()
    controller.run()


if __name__ == "__main__":
    main()
