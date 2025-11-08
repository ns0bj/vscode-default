#!/usr/bin/env python3
"""
VS Code Default Açıcı Ayarlayıcı
macOS için VS Code'u varsayılan dosya açıcı olarak ayarlayan interaktif script.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime
import time


class ProgressBar:
    """İlerleme çubuğu gösterimi için yardımcı sınıf."""

    def __init__(self, total_steps=5):
        self.total_steps = total_steps
        self.current_step = 0

    def show(self, message="İşlem devam ediyor..."):
        """İlerleme çubuğunu göster."""
        percentage = int((self.current_step / self.total_steps) * 100)
        filled = int((self.current_step / self.total_steps) * 12)
        bar = "#" * filled + "-" * (12 - filled)
        print(f"\n[{bar}] {percentage}% - {message}")

    def advance(self, message=""):
        """Bir sonraki adıma geç."""
        self.current_step += 1
        if message:
            self.show(message)

    def complete(self):
        """İşlemi tamamla."""
        self.current_step = self.total_steps
        self.show("✓ Tüm işlemler tamamlandı!")


class VSCodeSetup:
    """VS Code kurulum ve yapılandırma yöneticisi."""

    VSCODE_BUNDLE_ID = "com.microsoft.VSCode"
    VSCODE_STANDARD_PATH = "/Applications/Visual Studio Code.app"
    VSCODE_CLI_PATH = "/Applications/Visual Studio Code.app/Contents/Resources/app/bin"

    # Tüm mesleklere eklenen genel dosyalar
    COMMON_EXTENSIONS = [
        '.txt', '.md', '.markdown', '.rst',
        '.json', '.json5', '.yaml', '.yml', '.toml', '.xml',
        '.env', '.ini', '.conf', '.config',
        '.log', '.gitignore', '.gitattributes', '.editorconfig',
        '.dockerignore', 'Dockerfile', '.dockerfile',
        'Makefile', 'README', 'LICENSE', 'CHANGELOG'
    ]

    # Meslek profilleri ve özel dosya uzantıları
    DEVELOPER_PROFILES = {
        'ios': {
            'name': 'iOS Developer',
            'extensions': [
                '.swift', '.m', '.mm', '.h', '.hpp',
                '.plist', '.xcconfig', '.entitlements',
                '.storyboard', '.xib', '.xcassets',
                '.xcdatamodeld', '.xcmappingmodel'
            ]
        },
        'android': {
            'name': 'Android Developer',
            'extensions': [
                '.java', '.kt', '.kts',
                '.xml', '.gradle', '.properties',
                '.aidl', '.renderscript'
            ]
        },
        'frontend': {
            'name': 'Frontend Developer',
            'extensions': [
                '.js', '.jsx', '.mjs', '.cjs',
                '.ts', '.tsx', '.d.ts',
                '.html', '.htm', '.xhtml',
                '.css', '.scss', '.sass', '.less', '.stylus',
                '.vue', '.svelte', '.astro',
                '.ejs', '.pug', '.hbs', '.handlebars'
            ]
        },
        'backend_python': {
            'name': 'Backend Developer - Python',
            'extensions': [
                '.py', '.pyw', '.pyx', '.pyi',
                '.ipynb', '.pyc', '.pyo', '.pyd',
                'requirements.txt', 'Pipfile', 'poetry.lock'
            ]
        },
        'backend_java': {
            'name': 'Backend Developer - Java',
            'extensions': [
                '.java', '.jar', '.class', '.jsp',
                '.gradle', '.maven', '.properties',
                'pom.xml', 'build.gradle'
            ]
        },
        'backend_nodejs': {
            'name': 'Backend Developer - Node.js',
            'extensions': [
                '.js', '.mjs', '.cjs',
                '.ts', '.d.ts',
                'package.json', 'package-lock.json',
                'yarn.lock', 'tsconfig.json'
            ]
        },
        'backend_go': {
            'name': 'Backend Developer - Go',
            'extensions': [
                '.go', '.mod', '.sum',
                'go.mod', 'go.sum'
            ]
        },
        'backend_ruby': {
            'name': 'Backend Developer - Ruby',
            'extensions': [
                '.rb', '.rbw', '.rake', '.gemspec',
                'Gemfile', 'Gemfile.lock', 'Rakefile'
            ]
        },
        'backend_php': {
            'name': 'Backend Developer - PHP',
            'extensions': [
                '.php', '.php3', '.php4', '.php5', '.phtml',
                'composer.json', 'composer.lock'
            ]
        },
        'backend_rust': {
            'name': 'Backend Developer - Rust',
            'extensions': [
                '.rs', '.rlib',
                'Cargo.toml', 'Cargo.lock'
            ]
        },
        'fullstack': {
            'name': 'Full Stack Developer',
            'extensions': [
                '.js', '.jsx', '.ts', '.tsx',
                '.py', '.java', '.rb', '.php', '.go',
                '.html', '.css', '.scss', '.sass',
                '.sql', '.graphql', '.prisma'
            ]
        },
        'data_science': {
            'name': 'Data Scientist',
            'extensions': [
                '.py', '.ipynb', '.r', '.R', '.rmd',
                '.csv', '.tsv', '.parquet',
                '.sql', '.hql',
                '.pkl', '.pickle', '.h5', '.hdf5'
            ]
        },
        'ml_engineer': {
            'name': 'Machine Learning Engineer',
            'extensions': [
                '.py', '.ipynb',
                '.h5', '.hdf5', '.pkl', '.pickle',
                '.onnx', '.pb', '.tflite',
                '.pt', '.pth', '.safetensors'
            ]
        },
        'devops': {
            'name': 'DevOps Engineer',
            'extensions': [
                '.yaml', '.yml', '.json',
                '.sh', '.bash', '.zsh',
                'Dockerfile', '.dockerfile',
                'docker-compose.yml', 'docker-compose.yaml',
                '.tf', '.tfvars', '.hcl',
                'Jenkinsfile', '.gitlab-ci.yml', '.github'
            ]
        },
        'cloud': {
            'name': 'Cloud Engineer',
            'extensions': [
                '.yaml', '.yml', '.json',
                '.tf', '.tfvars', '.hcl',
                '.bicep', '.arm',
                'cloudformation.yml', 'cloudformation.yaml'
            ]
        },
        'security': {
            'name': 'Security Engineer',
            'extensions': [
                '.py', '.sh', '.bash',
                '.yaml', '.yml', '.json',
                '.pcap', '.cap',
                '.pem', '.crt', '.key'
            ]
        },
        'game_dev': {
            'name': 'Game Developer',
            'extensions': [
                '.cs', '.cpp', '.c', '.h', '.hpp',
                '.shader', '.glsl', '.hlsl',
                '.unity', '.unitypackage',
                '.uasset', '.umap',
                '.gd', '.godot'
            ]
        },
        'embedded': {
            'name': 'Embedded Systems Developer',
            'extensions': [
                '.c', '.cpp', '.h', '.hpp',
                '.s', '.asm', '.S',
                '.ino', '.pde',
                '.hex', '.bin', '.elf'
            ]
        },
        'mobile_crossplatform': {
            'name': 'Mobile Developer (Cross-platform)',
            'extensions': [
                '.dart', '.js', '.jsx', '.ts', '.tsx',
                'pubspec.yaml', 'pubspec.lock',
                'app.json', 'eas.json'
            ]
        },
        'database': {
            'name': 'Database Developer',
            'extensions': [
                '.sql', '.plsql', '.pls', '.pgsql',
                '.mysql', '.sqlite', '.db',
                '.cql', '.cypher',
                '.mongo', '.mongodb'
            ]
        },
        'cpp_dev': {
            'name': 'C/C++ Developer',
            'extensions': [
                '.c', '.cpp', '.cc', '.cxx', '.c++',
                '.h', '.hpp', '.hxx', '.h++', '.hh',
                'CMakeLists.txt', '.cmake',
                'Makefile', '.mk'
            ]
        }
    }

    def __init__(self):
        self.home = Path.home()
        self.shell_type = None
        self.config_file = None
        self.vscode_path = None
        self.progress = ProgressBar(total_steps=5)

    def clear_screen(self):
        """Ekranı temizle."""
        os.system('clear' if os.name == 'posix' else 'cls')

    def print_header(self):
        """Başlık yazdır."""
        print("\n" + "=" * 60)
        print("  VS Code Default Açıcı Ayarlayıcı")
        print("  macOS için VS Code Yapılandırma Aracı")
        print("=" * 60)

    def detect_shell(self):
        """Kullanıcının shell'ini tespit et."""
        if os.environ.get('ZSH_VERSION'):
            return 'zsh'
        elif os.environ.get('BASH_VERSION'):
            return 'bash'

        shell = os.environ.get('SHELL', '')
        if 'zsh' in shell:
            return 'zsh'
        elif 'bash' in shell:
            return 'bash'
        return 'unknown'

    def get_config_file(self):
        """Shell'e göre uygun config dosyasını belirle."""
        if self.shell_type == 'zsh':
            return self.home / '.zprofile'
        elif self.shell_type == 'bash':
            return self.home / '.bash_profile'
        return None

    def find_vscode(self):
        """VS Code kurulumunu bul."""
        # Standart lokasyonu kontrol et
        if Path(self.VSCODE_STANDARD_PATH).exists():
            return self.VSCODE_STANDARD_PATH

        # mdfind ile ara
        try:
            result = subprocess.run(
                ['mdfind', f'kMDItemCFBundleIdentifier == "{self.VSCODE_BUNDLE_ID}"'],
                capture_output=True,
                text=True,
                check=True,
                timeout=5
            )
            paths = [p for p in result.stdout.strip().split('\n') if p]
            if paths:
                return paths[0]
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            pass

        return None

    def ask_vscode_location(self):
        """Kullanıcıya VS Code lokasyonunu sor."""
        print("\n📍 VS Code Lokasyonu")
        print("-" * 60)

        auto_found = self.find_vscode()

        if auto_found:
            print(f"✓ VS Code bulundu: {auto_found}")
            response = input("\nBu lokasyonu kullanmak ister misiniz? (E/h): ").strip().lower()
            if response in ['e', 'evet', 'yes', 'y', '']:
                return auto_found

        print("\n🔍 VS Code bulunamadı veya farklı bir lokasyon belirtmek istiyorsunuz.")
        print("VS Code'un tam yolunu girin (örn: /Applications/Visual Studio Code.app)")
        print("veya 'q' ile çıkın.")

        while True:
            location = input("\nVS Code lokasyonu: ").strip()

            if location.lower() == 'q':
                print("\n❌ İşlem iptal edildi.")
                sys.exit(0)

            if Path(location).exists():
                return location
            else:
                print("❌ Bu lokasyon bulunamadı. Lütfen geçerli bir yol girin.")

    def check_duti_installed(self):
        """duti kurulu mu kontrol et."""
        return shutil.which('duti') is not None

    def ask_install_duti(self):
        """Kullanıcıya duti kurulumu için sor."""
        print("\n⚠️  duti aracı bulunamadı!")
        print("-" * 60)
        print("duti, macOS'ta varsayılan dosya açıcıları ayarlamak için gereklidir.")
        print("Homebrew kullanarak kurulum yapılabilir: brew install duti")

        response = input("\nduti'yi şimdi kurmak ister misiniz? (E/h): ").strip().lower()
        return response in ['e', 'evet', 'yes', 'y', '']

    def install_duti(self):
        """duti'yi Homebrew ile kur."""
        if not shutil.which('brew'):
            print("\n❌ Homebrew bulunamadı!")
            print("Lütfen önce Homebrew'i kurun: https://brew.sh")
            return False

        print("\n⏳ duti kuruluyor...")
        try:
            subprocess.run(['brew', 'install', 'duti'], check=True)
            print("✓ duti başarıyla kuruldu!")
            return True
        except subprocess.CalledProcessError:
            print("❌ duti kurulumu başarısız oldu.")
            return False

    def ask_path_setup(self):
        """PATH'e ekleme yapılsın mı sor."""
        print("\n🛠️  PATH Yapılandırması")
        print("-" * 60)
        print("VS Code'un komut satırı aracını (code) PATH'e eklemek ister misiniz?")
        print(f"Shell: {self.shell_type}")
        print(f"Config dosyası: {self.config_file}")

        response = input("\nPATH'e eklensin mi? (E/h): ").strip().lower()
        return response in ['e', 'evet', 'yes', 'y', '']

    def backup_config_file(self):
        """Config dosyasını yedekle."""
        if not self.config_file or not self.config_file.exists():
            return None

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_path = self.config_file.with_suffix(f'.backup_{timestamp}')
        shutil.copy2(self.config_file, backup_path)
        return backup_path

    def add_to_path(self):
        """VS Code CLI'yi PATH'e ekle."""
        if not self.config_file:
            print("❌ Config dosyası belirlenemedi.")
            return False

        # Config dosyası yoksa oluştur
        if not self.config_file.exists():
            self.config_file.touch()

        # Yedek al
        backup = self.backup_config_file()
        if backup:
            print(f"✓ Yedek oluşturuldu: {backup}")

        # Mevcut içeriği oku
        with open(self.config_file, 'r') as f:
            content = f.read()

        # Zaten eklenmişse uyar
        if self.VSCODE_CLI_PATH in content:
            print("ℹ️  VS Code CLI zaten PATH'te mevcut.")
            return True

        # PATH'e ekle
        path_entry = f'\n# VS Code CLI - Added by vscode-setup.py on {datetime.now().strftime("%Y-%m-%d")}\n'
        path_entry += f'export PATH="{self.VSCODE_CLI_PATH}:$PATH"\n'

        with open(self.config_file, 'a') as f:
            f.write(path_entry)

        print(f"✓ VS Code CLI PATH'e eklendi: {self.config_file}")
        print("ℹ️  Değişikliklerin aktif olması için yeni bir terminal açın veya şu komutu çalıştırın:")
        print(f"   source {self.config_file}")

        return True

    def show_profile_menu(self):
        """Meslek profili seçim menüsünü göster."""
        print("\n👤 Meslek Profili Seçimi")
        print("-" * 60)
        print("Hangi geliştirici profiline uygunuz? (Numarasını girin)\n")

        profiles = list(self.DEVELOPER_PROFILES.items())
        for idx, (key, profile) in enumerate(profiles, 1):
            ext_count = len(profile['extensions'])
            print(f"  {idx:2d}. {profile['name']:<40} ({ext_count} uzantı)")

        print("\n  Tüm profillerde bu genel dosyalar da VS Code ile açılacak:")
        print(f"  {', '.join(self.COMMON_EXTENSIONS[:10])}...")
        print(f"  (Toplam {len(self.COMMON_EXTENSIONS)} genel dosya türü)")

        while True:
            try:
                choice = input("\nSeçiminiz (1-{}): ".format(len(profiles))).strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(profiles):
                    return profiles[choice_num - 1][0]
                else:
                    print(f"❌ Lütfen 1-{len(profiles)} arası bir sayı girin.")
            except ValueError:
                print("❌ Lütfen geçerli bir sayı girin.")

    def set_file_associations(self, profile_key):
        """Seçilen profile göre dosya ilişkilendirmelerini ayarla."""
        profile = self.DEVELOPER_PROFILES[profile_key]
        extensions = profile['extensions'] + self.COMMON_EXTENSIONS

        print(f"\n⚙️  Dosya İlişkilendirmeleri Ayarlanıyor...")
        print(f"Profil: {profile['name']}")
        print(f"Toplam {len(extensions)} dosya türü ayarlanacak\n")

        success_count = 0
        failed = []

        for idx, ext in enumerate(extensions, 1):
            # Mini progress indicator
            progress_pct = int((idx / len(extensions)) * 100)
            print(f"\r  [{progress_pct:3d}%] {ext:<30}", end='', flush=True)

            try:
                subprocess.run(
                    ['duti', '-s', self.VSCODE_BUNDLE_ID, ext, 'all'],
                    check=True,
                    capture_output=True,
                    stderr=subprocess.STDOUT
                )
                success_count += 1
            except subprocess.CalledProcessError:
                failed.append(ext)

            # Küçük bir gecikme (duti'ye zaman tanı)
            time.sleep(0.05)

        print(f"\r  [100%] Tamamlandı!{' ' * 30}")
        print(f"\n✓ {success_count}/{len(extensions)} dosya türü başarıyla ayarlandı")

        if failed:
            print(f"\n⚠️  Ayarlanamayan dosya türleri ({len(failed)}):")
            for ext in failed[:5]:  # İlk 5'ini göster
                print(f"  - {ext}")
            if len(failed) > 5:
                print(f"  ... ve {len(failed) - 5} tane daha")

        return success_count, failed

    def run(self):
        """Ana çalıştırma fonksiyonu."""
        self.clear_screen()
        self.print_header()

        # Adım 1: Başlangıç
        self.progress.show("Başlatılıyor...")
        time.sleep(0.5)

        # Adım 2: VS Code lokasyonu
        self.progress.advance("VS Code lokasyonu tespit ediliyor...")
        self.vscode_path = self.ask_vscode_location()

        if not self.vscode_path:
            print("\n❌ VS Code bulunamadı. Lütfen VS Code'u kurun ve tekrar deneyin.")
            sys.exit(1)

        # Adım 3: Shell tespit ve PATH
        self.progress.advance("Shell tespit ediliyor ve PATH yapılandırması...")
        self.shell_type = self.detect_shell()
        self.config_file = self.get_config_file()

        print(f"\n✓ Shell tespit edildi: {self.shell_type}")

        if self.ask_path_setup():
            self.add_to_path()
        else:
            print("ℹ️  PATH yapılandırması atlandı.")

        # duti kontrolü
        if not self.check_duti_installed():
            if self.ask_install_duti():
                if not self.install_duti():
                    print("\n❌ duti kurulumu gerekli. İşlem sonlandırılıyor.")
                    sys.exit(1)
            else:
                print("\n❌ duti olmadan devam edilemiyor. İşlem sonlandırılıyor.")
                sys.exit(1)

        # Adım 4: Meslek profili seçimi
        self.progress.advance("Meslek profili seçiliyor...")
        profile_key = self.show_profile_menu()
        profile_name = self.DEVELOPER_PROFILES[profile_key]['name']

        # Adım 5: Dosya ilişkilendirmeleri
        self.progress.advance("Dosya ilişkilendirmeleri ayarlanıyor...")
        success_count, failed = self.set_file_associations(profile_key)

        # Tamamlandı
        self.progress.complete()

        print("\n" + "=" * 60)
        print("  🎉 Kurulum Tamamlandı!")
        print("=" * 60)
        print(f"Profil: {profile_name}")
        print(f"VS Code Lokasyonu: {self.vscode_path}")
        print(f"Başarılı İlişkilendirme: {success_count} dosya türü")
        print("\n💡 Artık ilgili dosyaları çift tıklayarak VS Code'da açabilirsiniz!")
        print()


def main():
    """Ana giriş noktası."""
    try:
        setup = VSCodeSetup()
        setup.run()
    except KeyboardInterrupt:
        print("\n\n⚠️  İşlem kullanıcı tarafından iptal edildi.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Beklenmeyen bir hata oluştu: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
