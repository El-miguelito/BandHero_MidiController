# 🎵 Dossier des Samples Audio

Placez vos fichiers audio de batterie dans ce dossier pour les utiliser avec votre contrôleur Band Hero.

## 📋 Fichiers Requis

L'application cherche les fichiers suivants (formats supportés: `.wav`, `.ogg`, `.mp3`):

| Fichier | Description | Pad correspondant |
|---------|-------------|-------------------|
| `kick.wav` | Grosse caisse | Pédale |
| `snare.wav` | Caisse claire | Pad rouge |
| `tom_high.wav` | Tom alto | Pad jaune |
| `tom_low.wav` | Tom basse | Pad bleu |
| `crash.wav` | Cymbale crash | Pad vert |
| `hihat.wav` | Charleston/Hi-hat | Cymbale jaune |

## 🎼 Formats Recommandés

- **Format**: WAV (non compressé) pour la meilleure qualité et réactivité
- **Fréquence d'échantillonnage**: 44100 Hz
- **Résolution**: 16 bits
- **Canaux**: Mono ou Stéréo

## 📥 Où Trouver des Samples

### Sources Gratuites:
1. **Freesound.org** - Large bibliothèque de sons gratuits
2. **LABS Drums** (Spitfire Audio) - Samples de batterie gratuits
3. **99Sounds** - Packs de batterie gratuits
4. **BBC Sound Effects** - Archive gratuite

### Recherche par mots-clés:
- "drum samples free"
- "acoustic drum kit samples"
- "one shot drum samples"

## ⚙️ Si Aucun Sample N'est Trouvé

L'application génère automatiquement des sons de remplacement (beeps) avec des fréquences différentes pour chaque pad. C'est pratique pour tester, mais l'ajout de vrais samples audio offre une bien meilleure expérience !

## 💡 Astuce

Vous pouvez tester différents kits de batterie en créant des sous-dossiers:
- `samples/acoustic/`
- `samples/electronic/`
- `samples/jazz/`

Puis modifiez le chemin dans `main.py`:
```python
controller = BandHeroDrumController(samples_dir="samples/acoustic")
```
