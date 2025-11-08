# VS Code Default File Handler Setup

An interactive Python script for macOS that sets Visual Studio Code as the default file handler with automatic language detection and developer profile support.

[![macOS](https://img.shields.io/badge/macOS-10.15%2B-blue.svg)](https://www.apple.com/macos/)
[![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/)
[![VS Code](https://img.shields.io/badge/VS%20Code-Compatible-green.svg)](https://code.visualstudio.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## Features

- **🌍 Multi-Language Support**: Automatically detects system language (Turkish, English, Spanish, German, French, Russian, Japanese, Arabic)
- **🔍 Auto VS Code Detection**: Automatically locates VS Code installation with manual override option
- **📊 Progress Tracking**: Visual progress bar showing completion percentage `[####----] 50%`
- **🐚 Shell Detection**: Automatically detects bash/zsh and configures appropriate config files
- **⚙️ PATH Management**: Adds VS Code CLI to PATH with safe backup and duplicate prevention
- **👥 21 Developer Profiles**: Pre-configured file extension sets for different developer types
- **🔒 Safe Operations**: Automatic backups before config modifications, no sudo required
- **🎯 Interactive Menu**: User-friendly question-answer system with progress indicators
- **🛠️ duti Integration**: Professional macOS file association management

## Table of Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Guide](#usage-guide)
- [Developer Profiles](#developer-profiles)
- [Language Support](#language-support)
- [Technical Details](#technical-details)
- [Security](#security)
- [Troubleshooting](#troubleshooting)
- [Uninstallation](#uninstallation)
- [Contributing](#contributing)
- [License](#license)

## Requirements

- **Operating System**: macOS 10.15 (Catalina) or later
- **Python**: Version 3.6 or higher (pre-installed on macOS)
- **Visual Studio Code**: [Download here](https://code.visualstudio.com/)
- **Homebrew**: For duti installation (script can guide you through this)
- **duti**: File association tool (automatically installable via script)

## Installation

### Option 1: Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/vscode-default.git
cd vscode-default

# Make executable
chmod +x src/vscode-setup.py

# Run
./src/vscode-setup.py
```

### Option 2: Direct Download

```bash
# Download the script
curl -O https://raw.githubusercontent.com/yourusername/vscode-default/main/src/vscode-setup.py

# Make executable
chmod +x vscode-setup.py

# Run
python3 vscode-setup.py
```

## Quick Start

**One-liner:**

```bash
python3 src/vscode-setup.py
```

The script will guide you through:
1. Finding your VS Code installation
2. Configuring your shell PATH
3. Selecting your developer profile
4. Setting up file associations

## Usage Guide

### Step-by-Step Process

#### Step 1: VS Code Location Detection
```
[##----------] 20% - Detecting VS Code location...

📍 VS Code Location
------------------------------------------------------------
✓ VS Code found: /Applications/Visual Studio Code.app
Would you like to use this location? (Y/n):
```

- Script auto-detects VS Code
- Option to specify custom location
- Press Enter to accept default

#### Step 2: Shell Detection and PATH Configuration
```
[####--------] 40% - Detecting shell and configuring PATH...

✓ Shell detected: zsh

🛠️  PATH Configuration
------------------------------------------------------------
Would you like to add VS Code command line tool (code) to PATH?
Shell: zsh
Config file: /Users/username/.zprofile

Add to PATH? (Y/n):
```

- Automatic shell detection (bash/zsh)
- Safe backup before modifications
- Optional PATH configuration

#### Step 3: duti Installation Check
```
⚠️  duti tool not found!
------------------------------------------------------------
duti is required to set default file handlers on macOS.
It can be installed using Homebrew: brew install duti

Would you like to install duti now? (Y/n):
```

- Automatic duti presence check
- Guided installation via Homebrew
- User confirmation before installation

#### Step 4: Developer Profile Selection
```
[######------] 60% - Selecting developer profile...

👤 Developer Profile Selection
------------------------------------------------------------
Which developer profile fits you? (Enter number)

   1. iOS Developer                              (12 extensions)
   2. Android Developer                          (7 extensions)
   3. Frontend Developer                         (21 extensions)
   4. Backend Developer - Python                 (9 extensions)
   5. Backend Developer - Java                   (8 extensions)
   ...
  21. C/C++ Developer                            (11 extensions)

  These common files will also open with VS Code in all profiles:
  .txt, .md, .markdown, .rst, .json, .json5, .yaml, .yml, .toml, .xml...
  (Total 24 common file types)

Your choice (1-21):
```

- 21 specialized developer profiles
- Profile-specific file extensions
- 24 common file types included in all profiles

#### Step 5: File Association Setup
```
[########----] 80% - Setting file associations...

⚙️  Setting File Associations...
Profile: Frontend Developer
Total 45 file types to be set

  [100%] Completed!

✓ 45/45 file types successfully set
```

- Real-time progress indicator
- Batch file association processing
- Error reporting for failed associations

#### Completion
```
[############] 100% - ✓ All operations completed!

============================================================
  🎉 Setup Completed!
============================================================
Profile: Frontend Developer
VS Code Location: /Applications/Visual Studio Code.app
Successful Associations: 45 file types

💡 You can now open files by double-clicking them in VS Code!
```

## Developer Profiles

### Available Profiles

| # | Profile | Key Extensions | Description |
|---|---------|----------------|-------------|
| 1 | **iOS Developer** | `.swift`, `.m`, `.mm`, `.h`, `.plist`, `.storyboard` | Swift, Objective-C, iOS-specific files |
| 2 | **Android Developer** | `.java`, `.kt`, `.kts`, `.xml`, `.gradle` | Java, Kotlin, Android project files |
| 3 | **Frontend Developer** | `.js`, `.jsx`, `.ts`, `.tsx`, `.html`, `.css`, `.vue` | Web frontend technologies |
| 4 | **Backend Developer - Python** | `.py`, `.pyw`, `.ipynb`, `requirements.txt` | Python development |
| 5 | **Backend Developer - Java** | `.java`, `.jar`, `.jsp`, `pom.xml` | Java backend development |
| 6 | **Backend Developer - Node.js** | `.js`, `.mjs`, `.ts`, `package.json` | Node.js backend |
| 7 | **Backend Developer - Go** | `.go`, `.mod`, `go.mod`, `go.sum` | Go programming |
| 8 | **Backend Developer - Ruby** | `.rb`, `.rake`, `Gemfile`, `Rakefile` | Ruby and Rails |
| 9 | **Backend Developer - PHP** | `.php`, `.phtml`, `composer.json` | PHP backend |
| 10 | **Backend Developer - Rust** | `.rs`, `Cargo.toml`, `Cargo.lock` | Rust development |
| 11 | **Full Stack Developer** | JS, TS, Python, Java, Ruby, PHP, Go, HTML, CSS, SQL | All-stack technologies |
| 12 | **Data Scientist** | `.py`, `.ipynb`, `.r`, `.R`, `.csv`, `.sql`, `.h5` | Data science and analysis |
| 13 | **Machine Learning Engineer** | `.py`, `.ipynb`, `.h5`, `.onnx`, `.pb`, `.pt` | ML models and notebooks |
| 14 | **DevOps Engineer** | `.yaml`, `.yml`, `.sh`, `Dockerfile`, `.tf` | DevOps and CI/CD |
| 15 | **Cloud Engineer** | `.yaml`, `.yml`, `.tf`, `.bicep`, `.arm` | Cloud infrastructure |
| 16 | **Security Engineer** | `.py`, `.sh`, `.yaml`, `.pcap`, `.pem` | Security and networking |
| 17 | **Game Developer** | `.cs`, `.cpp`, `.shader`, `.glsl`, `.unity` | Game engine files |
| 18 | **Embedded Systems Developer** | `.c`, `.cpp`, `.h`, `.s`, `.asm`, `.ino` | Embedded and IoT |
| 19 | **Mobile Developer (Cross-platform)** | `.dart`, `.js`, `.ts`, `pubspec.yaml` | Flutter, React Native |
| 20 | **Database Developer** | `.sql`, `.plsql`, `.mysql`, `.sqlite` | Database scripting |
| 21 | **C/C++ Developer** | `.c`, `.cpp`, `.h`, `CMakeLists.txt` | C and C++ programming |

### Common Files (Included in All Profiles)

Every profile includes these 24 common file types:

**Text Files:**
- `.txt`, `.md`, `.markdown`, `.rst`

**Configuration:**
- `.json`, `.json5`, `.yaml`, `.yml`, `.toml`, `.xml`, `.ini`, `.conf`, `.config`

**Development:**
- `.env`, `.log`, `.gitignore`, `.gitattributes`, `.editorconfig`

**Containers & Build:**
- `.dockerignore`, `Dockerfile`, `Makefile`

**Documentation:**
- `README`, `LICENSE`, `CHANGELOG`

## Language Support

The script automatically detects your system language and displays all interface text in your preferred language.

### Supported Languages

| Language | Code | Native Name | Auto-Detect |
|----------|------|-------------|-------------|
| English | `en` | English | ✅ Default |
| Turkish | `tr` | Türkçe | ✅ |
| Spanish | `es` | Español | ✅ |
| German | `de` | Deutsch | ✅ |
| French | `fr` | Français | ✅ |
| Russian | `ru` | Русский | ✅ |
| Japanese | `ja` | 日本語 | ✅ |
| Arabic | `ar` | العربية | ✅ |

### How Language Detection Works

```python
# Automatically detects from macOS system locale
# Example: tr_TR → Turkish interface
# Example: en_US → English interface
# Example: ja_JP → Japanese interface
```

If your system language is not supported, the script defaults to English.

## Technical Details

### Shell Configuration

The script automatically detects and configures the appropriate shell:

**For zsh (macOS 10.15+):**
- Modifies: `~/.zprofile`
- Adds PATH entry for VS Code CLI

**For bash (macOS < 10.15):**
- Modifies: `~/.bash_profile`
- Adds PATH entry for VS Code CLI

### PATH Configuration

**VS Code CLI Path:**
```
/Applications/Visual Studio Code.app/Contents/Resources/app/bin
```

**Added to config file:**
```bash
# VS Code CLI - Added by vscode-setup.py on 2025-01-09
export PATH="/Applications/Visual Studio Code.app/Contents/Resources/app/bin:$PATH"
```

**Activate immediately:**
```bash
# For zsh
source ~/.zprofile

# For bash
source ~/.bash_profile
```

### Backup System

Before any modification, the script creates timestamped backups:

```
~/.zprofile.backup_20250109_143022
~/.bash_profile.backup_20250109_143022
```

### File Association Method

Uses `duti` for reliable file association management:

```bash
# General format
duti -s com.microsoft.VSCode .extension all

# Examples
duti -s com.microsoft.VSCode .py all
duti -s com.microsoft.VSCode .js all
duti -s com.microsoft.VSCode .md all
```

### VS Code Bundle Identifier

```
com.microsoft.VSCode
```

## Security

### Safety Features

✅ **No sudo required** - All operations in user space
✅ **Automatic backups** - Config files backed up before modification
✅ **Duplicate prevention** - Checks for existing PATH entries
✅ **User confirmation** - Every operation requires approval
✅ **Reversible changes** - Easy rollback via backups
✅ **Read-only detection** - Only modifies user-owned files

### What Gets Modified

**Modified Files:**
- Shell config file (`~/.zprofile` or `~/.bash_profile`)
- macOS LaunchServices database (via duti)

**NOT Modified:**
- System files
- Application binaries
- Other user preferences

### Permissions

**Required:**
- Read access to `/Applications`
- Write access to home directory (`~`)

**NOT Required:**
- Administrator (sudo) privileges
- System file modifications

## Troubleshooting

### VS Code Not Found

**Solution 1: Standard Installation**
```bash
# Install VS Code to standard location
/Applications/Visual Studio Code.app
```

**Solution 2: Manual Path**
- Run script
- When prompted, enter custom path
- Example: `/Users/username/Apps/Visual Studio Code.app`

### duti Not Installed

**Install via Homebrew:**
```bash
brew install duti
```

**Install Homebrew first (if needed):**
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### PATH Not Working

**Reload shell configuration:**
```bash
# For zsh
source ~/.zprofile

# For bash
source ~/.bash_profile

# Or open a new terminal window
```

**Verify PATH:**
```bash
echo $PATH | grep "Visual Studio Code"
```

**Test VS Code CLI:**
```bash
code --version
```

### File Associations Not Working

**Rebuild LaunchServices database:**
```bash
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -kill -r -domain local -domain system -domain user
```

**Manual association:**
1. Right-click any file
2. Select "Get Info"
3. Under "Open with", select VS Code
4. Click "Change All..."

### Shell Not Detected

**Check current shell:**
```bash
echo $SHELL
```

**Manually specify in script:**
```python
# Edit vscode-setup.py
self.shell_type = 'zsh'  # or 'bash'
```

### Permission Denied Errors

**Make script executable:**
```bash
chmod +x vscode-setup.py
```

**Check file ownership:**
```bash
ls -la ~/.zprofile
```

## Uninstallation

### Remove PATH Entry

**Option 1: Restore from backup**
```bash
# Find your backup file
ls -la ~ | grep backup

# Restore it
cp ~/.zprofile.backup_TIMESTAMP ~/.zprofile

# Reload
source ~/.zprofile
```

**Option 2: Manual removal**
```bash
# Edit config file
nano ~/.zprofile  # or ~/.bash_profile

# Remove lines between:
# VS Code CLI - Added by vscode-setup.py
# export PATH="...Visual Studio Code..."

# Save and reload
source ~/.zprofile
```

### Reset File Associations

**Via Finder:**
1. Right-click file type (e.g., `.py` file)
2. Select "Get Info"
3. Under "Open with", select different app
4. Click "Change All..."

**Via duti:**
```bash
# Set to default app (e.g., TextEdit for .txt)
duti -s com.apple.TextEdit .txt all
```

### Complete Cleanup

```bash
# Remove backups
rm ~/.zprofile.backup_*
rm ~/.bash_profile.backup_*

# Remove downloaded script
rm vscode-setup.py

# Rebuild LaunchServices
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -kill -r -domain local -domain system -domain user
```

## Contributing

Contributions are welcome! Here's how you can help:

### Reporting Issues

1. Check [existing issues](https://github.com/yourusername/vscode-default/issues)
2. Create detailed bug report with:
   - macOS version
   - Python version
   - Shell type (bash/zsh)
   - Error messages
   - Steps to reproduce

### Suggesting Features

1. Open an issue with `[Feature Request]` prefix
2. Describe the feature and use case
3. Explain why it would be useful

### Pull Requests

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test thoroughly on macOS
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open Pull Request

### Development Guidelines

- Follow existing code style
- Add comments for complex logic
- Test on multiple macOS versions if possible
- Update README if adding features

## FAQ

**Q: Does this work on Windows or Linux?**
A: No, this script is specifically designed for macOS and uses macOS-specific tools (duti, LaunchServices).

**Q: Will this break my existing file associations?**
A: No, it only changes associations for the file types you select. Other associations remain unchanged.

**Q: Can I run this multiple times?**
A: Yes, the script is idempotent and safe to run multiple times. It checks for existing configurations.

**Q: Do I need to restart my Mac?**
A: No restart required. You only need to open a new terminal window for PATH changes.

**Q: Can I add custom file extensions?**
A: Yes, edit the `DEVELOPER_PROFILES` dictionary in the script to add custom extensions.

**Q: How do I update to a new version?**
A: Pull the latest changes with `git pull` or download the new version and run it.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [duti](https://github.com/moretension/duti) - macOS file association tool
- [Visual Studio Code](https://code.visualstudio.com/) - Excellent code editor
- macOS developer community

## Version History

### v1.0.0 (2025-01-09)
- Initial release
- 21 developer profiles
- 8 language support
- Automatic VS Code detection
- Shell detection and PATH management
- Progress bar visualization
- duti integration
- Interactive menu system
- Safe config file management
- Automatic backup system

---

**Note:** This script is designed exclusively for macOS. Windows and Linux are not supported.

**Platform:** macOS 10.15+ (Catalina, Big Sur, Monterey, Ventura, Sonoma)
**Python:** 3.6+
**Dependencies:** duti (auto-installable)
