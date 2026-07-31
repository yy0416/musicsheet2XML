# 🎵 PianoToSax - Smart Sheet Music Converter / 智能乐谱识别与转换工具 / Convertisseur de Partitions Intelligent

<p align="center">
  <a href="#-中文">中文</a> •
  <a href="#-english">English</a> •
  <a href="#-français">Français</a>
</p>

---

## 🇨🇳 中文

一个基于 Python 和 OMR（光学乐谱识别）技术的智能乐谱转换工具。能够自动识别上传的钢琴五线谱照片，提取完整和弦与双手声部，并按需导出为适合萨克斯（中音/次中音）演奏的移调 MusicXML 乐谱。

### ✨ 核心功能

- 📸 **乐谱图像识别**：基于 `oemer` OMR 引擎，支持高清晰度的五线谱图像识别。
- 🎼 **原样完整导出**：导出原始 C 调钢琴谱，100% 保留双手声部与复杂和弦，不破坏原谱结构。
- 🎷 **智能移调与降维**：
  - **中音萨克斯 (Eb 调)**：自动进行降小三分音程移调，并提取主旋律单音。
  - **次中音萨克斯 (Bb 调)**：自动进行大二度音程移调，并提取主旋律单音。
- 🎯 **按需勾选生成**：界面提供复选框，勾选需要的格式才进行计算导出，节省算力。
- 🖥️ **本地 Web 交互**：采用 Gradio 构建简单易用的网页界面，支持图片拖拽上传与一键下载结果。

### 🚀 快速上手

1. **安装依赖**：

   ```bash
   pip install oemer music21 pillow gradio==3.50.2 "pydantic<2.0.0"
   ```

2. **运行程序**：

```bash
   python3 main.py
```

3. **打开浏览器访问 http://127.0.0.1:7861 即可使用。**

---

## 🇬🇧 English

A Python-based smart sheet music converter using OMR (Optical Music Recognition) technology. It automatically recognizes uploaded piano sheet music images, preserves full chords and two-hand staves, and exports transposed MusicXML files tailored for Alto and Tenor Saxophones.

### ✨ Key Features

📸 OMR Image Recognition: Powered by the oemer engine to digitize printed staff photos.

🎼 Full Original Export: Generates raw C-key piano scores, preserving 100% of the staves and complex chords.

🎷 Smart Transposition:

Alto Saxophone (Eb): Transposes by a minor third down and extracts the main melody line.

Tenor Saxophone (Bb): Transposes by a Major second up and extracts the main melody line.

🎯 On-Demand Generation: Checkboxes allow you to generate only the formats you actually need.

🖥️ Web Interface: Simple and clean Gradio GUI supporting drag-and-drop uploads and direct XML downloads.

### 🚀 Quick Start

Install Dependencies:

1. **Install Dependencies**:

   ```bash
   pip install oemer music21 pillow gradio==3.50.2 "pydantic<2.0.0"
   ```

2. **Launch Application**:

   ```bash
   python3 main.py
   ```

3. **Access Interface**: Open your browser and head to `http://127.0.0.1:7861`.

---

## 🇫🇷 Français

Un outil intelligent de conversion de partitions basé sur Python et la technologie OMR (Reconnaissance Optique de Musique). Il reconnaît automatiquement les photos de partitions de piano, conserve l'intégralité des accords et des deux mains, et exporte des fichiers MusicXML transposés sur mesure pour saxophone alto et ténor.

### ✨ Fonctionnalités Principales

📸 Reconnaissance OMR : Propulsé par le moteur oemer pour numériser les images de partitions.

🎼 Export Intégral du Piano : Génère la partition originale en Do majeure sans altérer la structure ni supprimer les accords.

🎷 Transposition Intelligente :

Saxophone Alto (Mi♭) : Transposition automatique (tierce mineure inférieure) avec extraction de la ligne mélodique.

Saxophone Ténor (Si♭) : Transposition automatique (seconde majeure supérieure) avec extraction de la ligne mélodique.

🎯 Génération à la Demande : Cochez uniquement les formats dont vous avez besoin pour économiser du temps de calcul.

🖥️ Interface Web Locale : Interface simple via Gradio, prenant en charge le glisser-déposer d'images et le téléchargement direct.

### 🚀 Démarrage Rapide

1. **Installer les Dépendances** :

   ```bash
   pip install oemer music21 pillow gradio==3.50.2 "pydantic<2.0.0"
   ```

2. **Lancer l'Application** :

   ```bash
   python3 main.py
   ```

3. **Accéder à l'Interface** : Ouvrez votre navigateur sur `http://127.0.0.1:7861`.

---
