# VS Code Default Açıcı Ayarlayıcı

macOS için Visual Studio Code'u varsayılan dosya açıcı olarak ayarlayan interaktif Python scripti.

## Özellikler

- **Otomatik VS Code Tespiti**: VS Code kurulumunu otomatik olarak bulur
- **İlerleme Göstergesi**: Progress bar ile adım adım ilerleme görüntüleme
- **Shell Tespit**: bash ve zsh otomatik tespit edilir
- **PATH Yönetimi**: VS Code CLI'yi PATH'e otomatik ekleme
- **20+ Meslek Profili**: Farklı developer türlerine özel dosya uzantı setleri
- **Güvenli İşlem**: Config dosyalarını yedekleyerek güvenli değişiklik
- **Interactive Menü**: Kullanıcı dostu soru-cevap sistemi
- **duti Entegrasyonu**: macOS dosya ilişkilendirmelerini profesyonelce yönetme

## Gereksinimler

- macOS 10.15 (Catalina) veya üzeri
- Python 3.6+
- Visual Studio Code
- Homebrew (duti kurulumu için)
- duti (otomatik kurulabilir)

## Kurulum

### 1. Repository'yi Klonlayın

```bash
git clone https://github.com/yourusername/vscode-setup.git
cd vscode-setup
```

### 2. Script'i Çalıştırılabilir Yapın

```bash
chmod +x vscode-setup.py
```

### 3. Script'i Çalıştırın

```bash
python3 vscode-setup.py
```

veya

```bash
./vscode-setup.py
```

## Kullanım

Script çalıştırıldığında size adım adım sorular soracaktır:

### Adım 1: VS Code Lokasyonu
```
[##----------] 20% - VS Code lokasyonu tespit ediliyor...

✓ VS Code bulundu: /Applications/Visual Studio Code.app
Bu lokasyonu kullanmak ister misiniz? (E/h):
```

### Adım 2: Shell Tespit ve PATH Yapılandırması
```
[####--------] 40% - Shell tespit ediliyor ve PATH yapılandırması...

✓ Shell tespit edildi: zsh

VS Code'un komut satırı aracını (code) PATH'e eklemek ister misiniz?
Shell: zsh
Config dosyası: /Users/kullanici/.zprofile

PATH'e eklensin mi? (E/h):
```

### Adım 3: duti Kontrolü
```
⚠️  duti aracı bulunamadı!
duti, macOS'ta varsayılan dosya açıcıları ayarlamak için gereklidir.
Homebrew kullanarak kurulum yapılabilir: brew install duti

duti'yi şimdi kurmak ister misiniz? (E/h):
```

### Adım 4: Meslek Profili Seçimi
```
[######------] 60% - Meslek profili seçiliyor...

👤 Meslek Profili Seçimi
------------------------------------------------------------
Hangi geliştirici profiline uygunuz? (Numarasını girin)

   1. iOS Developer                              (12 uzantı)
   2. Android Developer                          (7 uzantı)
   3. Frontend Developer                         (21 uzantı)
   4. Backend Developer - Python                 (9 uzantı)
   5. Backend Developer - Java                   (8 uzantı)
   ...

Seçiminiz (1-20):
```

### Adım 5: Dosya İlişkilendirmeleri
```
[########----] 80% - Dosya ilişkilendirmeleri ayarlanıyor...

⚙️  Dosya İlişkilendirmeleri Ayarlanıyor...
Profil: Frontend Developer
Toplam 45 dosya türü ayarlanacak

  [100%] Tamamlandı!

✓ 45/45 dosya türü başarıyla ayarlandı
```

### Tamamlanma
```
[############] 100% - ✓ Tüm işlemler tamamlandı!

============================================================
  🎉 Kurulum Tamamlandı!
============================================================
Profil: Frontend Developer
VS Code Lokasyonu: /Applications/Visual Studio Code.app
Başarılı İlişkilendirme: 45 dosya türü

💡 Artık ilgili dosyaları çift tıklayarak VS Code'da açabilirsiniz!
```

## Meslek Profilleri

Script aşağıdaki meslek profillerini destekler:

| # | Profil | Özel Uzantılar | Açıklama |
|---|--------|----------------|----------|
| 1 | **iOS Developer** | `.swift`, `.m`, `.mm`, `.h`, `.plist`, `.storyboard`, `.xib` | Swift, Objective-C ve iOS özel dosyaları |
| 2 | **Android Developer** | `.java`, `.kt`, `.kts`, `.xml`, `.gradle` | Java, Kotlin ve Android özel dosyaları |
| 3 | **Frontend Developer** | `.js`, `.jsx`, `.ts`, `.tsx`, `.html`, `.css`, `.scss`, `.vue` | Web frontend teknolojileri |
| 4 | **Backend Developer - Python** | `.py`, `.pyw`, `.pyx`, `.ipynb`, `requirements.txt` | Python ve ilgili dosyalar |
| 5 | **Backend Developer - Java** | `.java`, `.jar`, `.jsp`, `.gradle`, `pom.xml` | Java backend teknolojileri |
| 6 | **Backend Developer - Node.js** | `.js`, `.mjs`, `.ts`, `package.json`, `yarn.lock` | Node.js backend |
| 7 | **Backend Developer - Go** | `.go`, `.mod`, `go.mod`, `go.sum` | Go programlama |
| 8 | **Backend Developer - Ruby** | `.rb`, `.rake`, `Gemfile`, `Rakefile` | Ruby ve Rails |
| 9 | **Backend Developer - PHP** | `.php`, `.phtml`, `composer.json` | PHP backend |
| 10 | **Backend Developer - Rust** | `.rs`, `Cargo.toml`, `Cargo.lock` | Rust programlama |
| 11 | **Full Stack Developer** | JS, TS, Python, Java, Ruby, PHP, Go, HTML, CSS, SQL | Tüm stack teknolojileri |
| 12 | **Data Scientist** | `.py`, `.ipynb`, `.r`, `.R`, `.csv`, `.sql`, `.h5`, `.pkl` | Data science ve analiz |
| 13 | **Machine Learning Engineer** | `.py`, `.ipynb`, `.h5`, `.onnx`, `.pb`, `.pt`, `.pth` | ML model ve notebook dosyaları |
| 14 | **DevOps Engineer** | `.yaml`, `.yml`, `.sh`, `Dockerfile`, `.tf`, `Jenkinsfile` | DevOps ve CI/CD |
| 15 | **Cloud Engineer** | `.yaml`, `.yml`, `.tf`, `.bicep`, `.arm` | Cloud infrastructure |
| 16 | **Security Engineer** | `.py`, `.sh`, `.yaml`, `.pcap`, `.pem`, `.crt` | Security ve network |
| 17 | **Game Developer** | `.cs`, `.cpp`, `.shader`, `.glsl`, `.unity`, `.gd` | Game engine dosyaları |
| 18 | **Embedded Systems Developer** | `.c`, `.cpp`, `.h`, `.s`, `.asm`, `.ino`, `.hex` | Embedded ve IoT |
| 19 | **Mobile Developer (Cross-platform)** | `.dart`, `.js`, `.jsx`, `.ts`, `pubspec.yaml`, `app.json` | Flutter, React Native |
| 20 | **Database Developer** | `.sql`, `.plsql`, `.mysql`, `.sqlite`, `.cql`, `.mongo` | Database scripting |
| 21 | **C/C++ Developer** | `.c`, `.cpp`, `.h`, `.hpp`, `CMakeLists.txt`, `Makefile` | C ve C++ programlama |

### Genel Dosyalar (Tüm Profillerde)

Her profil seçiminde aşağıdaki genel dosya türleri de VS Code ile açılacak şekilde ayarlanır:

- **Metin**: `.txt`, `.md`, `.markdown`, `.rst`
- **Yapılandırma**: `.json`, `.json5`, `.yaml`, `.yml`, `.toml`, `.xml`, `.ini`, `.conf`, `.config`
- **Environment**: `.env`
- **Log**: `.log`
- **Git**: `.gitignore`, `.gitattributes`
- **Editor**: `.editorconfig`
- **Docker**: `.dockerignore`, `Dockerfile`
- **Build**: `Makefile`, `CMakeLists.txt`
- **Dokümantasyon**: `README`, `LICENSE`, `CHANGELOG`

**Toplam**: 24 genel dosya türü

## Teknik Detaylar

### Shell Tespit

Script otomatik olarak kullanıcının shell'ini tespit eder:

- **zsh** için: `~/.zprofile` düzenlenir
- **bash** için: `~/.bash_profile` düzenlenir

### PATH Ekleme

VS Code CLI path'i:
```
/Applications/Visual Studio Code.app/Contents/Resources/app/bin
```

Config dosyasına eklenen satır:
```bash
# VS Code CLI - Added by vscode-setup.py on 2025-01-09
export PATH="/Applications/Visual Studio Code.app/Contents/Resources/app/bin:$PATH"
```

### Yedekleme

Config dosyası değiştirilmeden önce otomatik yedeklenir:
```
~/.zprofile.backup_20250109_143022
```

### duti Kullanımı

Her dosya türü için şu komut çalıştırılır:
```bash
duti -s com.microsoft.VSCode .uzanti all
```

Örnek:
```bash
duti -s com.microsoft.VSCode .py all
duti -s com.microsoft.VSCode .js all
```

## Güvenlik

- ✅ Config dosyaları değiştirilmeden önce yedeklenir
- ✅ PATH'e duplicate ekleme kontrol edilir
- ✅ Sadece kullanıcı home directory'sine yazılır (sudo gerektirmez)
- ✅ Tüm işlemler kullanıcı onayı ile yapılır
- ✅ İşlem geri alınabilir (backup dosyalarından)

## Geri Alma

Eğer değişiklikleri geri almak isterseniz:

### 1. PATH Değişikliğini Geri Al

```bash
# Backup dosyasını geri yükle
cp ~/.zprofile.backup_TIMESTAMP ~/.zprofile

# veya manuel olarak silme
nano ~/.zprofile
# "VS Code CLI - Added by vscode-setup.py" satırını sil
```

### 2. Dosya İlişkilendirmelerini Sıfırla

macOS varsayılanlarına dönmek için Finder'dan:
1. Dosyaya sağ tıklayın
2. "Get Info" seçin
3. "Open with" bölümünden başka bir uygulama seçin
4. "Change All..." ile tüm dosyalar için uygulayın

## Sorun Giderme

### duti Kurulu Değil

```bash
brew install duti
```

### Homebrew Kurulu Değil

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### VS Code Bulunamıyor

VS Code'u standart lokasyona kurun:
```
/Applications/Visual Studio Code.app
```

veya script çalıştırıldığında manuel olarak lokasyonu belirtin.

### Shell Tespit Edilemiyor

Manuel olarak belirtmek için script'i düzenleyin:
```python
self.shell_type = 'zsh'  # veya 'bash'
```

### PATH Çalışmıyor

Yeni terminal penceresi açın veya:
```bash
source ~/.zprofile  # zsh için
source ~/.bash_profile  # bash için
```

### Dosya İlişkilendirmeleri Çalışmıyor

Launch Services veritabanını yenileyin:
```bash
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -kill -r -domain local -domain system -domain user
```

## Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/yeniOzellik`)
3. Commit edin (`git commit -m 'Yeni özellik: XYZ'`)
4. Push edin (`git push origin feature/yeniOzellik`)
5. Pull Request açın

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## İletişim

Sorularınız ve önerileriniz için issue açabilirsiniz.

## Sürüm Geçmişi

### v1.0.0 (2025-01-09)
- İlk sürüm
- 20+ meslek profili desteği
- Otomatik VS Code tespit
- Shell tespit ve PATH yönetimi
- Progress bar gösterimi
- duti entegrasyonu
- Interactive menü sistemi
- Güvenli config dosyası yönetimi

## Teşekkürler

- [duti](https://github.com/moretension/duti) - macOS dosya ilişkilendirme aracı
- [Visual Studio Code](https://code.visualstudio.com/) - Harika bir editör
- macOS geliştirici topluluğuna

---

**Not**: Bu script yalnızca macOS için tasarlanmıştır. Windows veya Linux desteği bulunmamaktadır.
