#!/usr/bin/env python3
"""
VS Code Default Açıcı Ayarlayıcı
macOS için VS Code'u varsayılan dosya açıcı olarak ayarlayan interaktif script.
"""

import os
import sys
import subprocess
import shutil
import locale
from pathlib import Path
from datetime import datetime
import time


class Localization:
    """Lokalizasyon yönetimi - Sistem diline göre Türkçe/İngilizce destek."""

    MESSAGES = {
        'tr': {
            # Başlık ve genel
            'title': 'VS Code Default Açıcı Ayarlayıcı',
            'subtitle': 'macOS için VS Code Yapılandırma Aracı',
            'starting': 'Başlatılıyor...',
            'detecting_vscode': 'VS Code lokasyonu tespit ediliyor...',
            'detecting_shell': 'Shell tespit ediliyor ve PATH yapılandırması...',
            'selecting_profile': 'Meslek profili seçiliyor...',
            'setting_associations': 'Dosya ilişkilendirmeleri ayarlanıyor...',
            'all_done': '✓ Tüm işlemler tamamlandı!',
            'completed': 'Tamamlandı!',

            # VS Code lokasyon
            'vscode_location': 'VS Code Lokasyonu',
            'vscode_found': 'VS Code bulundu',
            'use_this_location': 'Bu lokasyonu kullanmak ister misiniz? (E/h)',
            'vscode_not_found_or_custom': 'VS Code bulunamadı veya farklı bir lokasyon belirtmek istiyorsunuz.',
            'enter_vscode_path': "VS Code'un tam yolunu girin (örn: /Applications/Visual Studio Code.app)",
            'or_quit': "veya 'q' ile çıkın.",
            'vscode_location_prompt': 'VS Code lokasyonu',
            'operation_cancelled': 'İşlem iptal edildi.',
            'location_not_found': 'Bu lokasyon bulunamadı. Lütfen geçerli bir yol girin.',
            'vscode_not_found_error': 'VS Code bulunamadı. Lütfen VS Code\'u kurun ve tekrar deneyin.',

            # Shell ve PATH
            'shell_detected': 'Shell tespit edildi',
            'path_config': 'PATH Yapılandırması',
            'path_config_question': "VS Code'un komut satırı aracını (code) PATH'e eklemek ister misiniz?",
            'shell': 'Shell',
            'config_file': 'Config dosyası',
            'add_to_path': "PATH'e eklensin mi? (E/h)",
            'backup_created': 'Yedek oluşturuldu',
            'vscode_cli_added': "VS Code CLI PATH'e eklendi",
            'vscode_cli_already_in_path': "VS Code CLI zaten PATH'te mevcut.",
            'reload_terminal': 'Değişikliklerin aktif olması için yeni bir terminal açın veya şu komutu çalıştırın:',
            'source_command': 'source',
            'config_file_not_determined': 'Config dosyası belirlenemedi.',
            'path_config_skipped': 'PATH yapılandırması atlandı.',

            # duti
            'duti_not_found': 'duti aracı bulunamadı!',
            'duti_description': "duti, macOS'ta varsayılan dosya açıcıları ayarlamak için gereklidir.",
            'duti_install_command': 'Homebrew kullanarak kurulum yapılabilir: brew install duti',
            'install_duti_now': "duti'yi şimdi kurmak ister misiniz? (E/h)",
            'homebrew_not_found': 'Homebrew bulunamadı!',
            'install_homebrew_first': 'Lütfen önce Homebrew\'i kurun: https://brew.sh',
            'installing_duti': 'duti kuruluyor...',
            'duti_installed': 'duti başarıyla kuruldu!',
            'duti_install_failed': 'duti kurulumu başarısız oldu.',
            'duti_required': 'duti kurulumu gerekli. İşlem sonlandırılıyor.',
            'cannot_continue_without_duti': 'duti olmadan devam edilemiyor. İşlem sonlandırılıyor.',

            # Profil seçimi
            'profile_selection': 'Meslek Profili Seçimi',
            'which_profile': 'Hangi geliştirici profiline uygunuz? (Numarasını girin)',
            'extensions': 'uzantı',
            'common_files_info': 'Tüm profillerde bu genel dosyalar da VS Code ile açılacak:',
            'total_common_files': 'Toplam {count} genel dosya türü',
            'your_choice': 'Seçiminiz (1-{max})',
            'enter_valid_number': 'Lütfen 1-{max} arası bir sayı girin.',
            'enter_valid_number_only': 'Lütfen geçerli bir sayı girin.',

            # Dosya ilişkilendirme
            'setting_file_associations': 'Dosya İlişkilendirmeleri Ayarlanıyor...',
            'profile': 'Profil',
            'total_file_types': 'Toplam {count} dosya türü ayarlanacak',
            'file_types_set': '{success}/{total} dosya türü başarıyla ayarlandı',
            'failed_file_types': 'Ayarlanamayan dosya türleri ({count}):',
            'and_more': '... ve {count} tane daha',

            # Tamamlanma
            'setup_completed': '🎉 Kurulum Tamamlandı!',
            'successful_associations': 'Başarılı İlişkilendirme',
            'file_types': 'dosya türü',
            'final_message': '💡 Artık ilgili dosyaları çift tıklayarak VS Code\'da açabilirsiniz!',

            # Hata mesajları
            'operation_cancelled_by_user': 'İşlem kullanıcı tarafından iptal edildi.',
            'unexpected_error': 'Beklenmeyen bir hata oluştu',
        },
        'en': {
            # Title and general
            'title': 'VS Code Default File Handler Setup',
            'subtitle': 'VS Code Configuration Tool for macOS',
            'starting': 'Starting...',
            'detecting_vscode': 'Detecting VS Code location...',
            'detecting_shell': 'Detecting shell and configuring PATH...',
            'selecting_profile': 'Selecting developer profile...',
            'setting_associations': 'Setting file associations...',
            'all_done': '✓ All operations completed!',
            'completed': 'Completed!',

            # VS Code location
            'vscode_location': 'VS Code Location',
            'vscode_found': 'VS Code found',
            'use_this_location': 'Would you like to use this location? (Y/n)',
            'vscode_not_found_or_custom': 'VS Code not found or you want to specify a different location.',
            'enter_vscode_path': 'Enter the full path to VS Code (e.g., /Applications/Visual Studio Code.app)',
            'or_quit': "or press 'q' to quit.",
            'vscode_location_prompt': 'VS Code location',
            'operation_cancelled': 'Operation cancelled.',
            'location_not_found': 'Location not found. Please enter a valid path.',
            'vscode_not_found_error': 'VS Code not found. Please install VS Code and try again.',

            # Shell and PATH
            'shell_detected': 'Shell detected',
            'path_config': 'PATH Configuration',
            'path_config_question': 'Would you like to add VS Code command line tool (code) to PATH?',
            'shell': 'Shell',
            'config_file': 'Config file',
            'add_to_path': 'Add to PATH? (Y/n)',
            'backup_created': 'Backup created',
            'vscode_cli_added': 'VS Code CLI added to PATH',
            'vscode_cli_already_in_path': 'VS Code CLI already in PATH.',
            'reload_terminal': 'To activate changes, open a new terminal or run:',
            'source_command': 'source',
            'config_file_not_determined': 'Config file could not be determined.',
            'path_config_skipped': 'PATH configuration skipped.',

            # duti
            'duti_not_found': 'duti tool not found!',
            'duti_description': 'duti is required to set default file handlers on macOS.',
            'duti_install_command': 'It can be installed using Homebrew: brew install duti',
            'install_duti_now': 'Would you like to install duti now? (Y/n)',
            'homebrew_not_found': 'Homebrew not found!',
            'install_homebrew_first': 'Please install Homebrew first: https://brew.sh',
            'installing_duti': 'Installing duti...',
            'duti_installed': 'duti installed successfully!',
            'duti_install_failed': 'duti installation failed.',
            'duti_required': 'duti installation required. Terminating process.',
            'cannot_continue_without_duti': 'Cannot continue without duti. Terminating process.',

            # Profile selection
            'profile_selection': 'Developer Profile Selection',
            'which_profile': 'Which developer profile fits you? (Enter number)',
            'extensions': 'extensions',
            'common_files_info': 'These common files will also open with VS Code in all profiles:',
            'total_common_files': 'Total {count} common file types',
            'your_choice': 'Your choice (1-{max})',
            'enter_valid_number': 'Please enter a number between 1-{max}.',
            'enter_valid_number_only': 'Please enter a valid number.',

            # File associations
            'setting_file_associations': 'Setting File Associations...',
            'profile': 'Profile',
            'total_file_types': 'Total {count} file types to be set',
            'file_types_set': '{success}/{total} file types successfully set',
            'failed_file_types': 'Failed file types ({count}):',
            'and_more': '... and {count} more',

            # Completion
            'setup_completed': '🎉 Setup Completed!',
            'successful_associations': 'Successful Associations',
            'file_types': 'file types',
            'final_message': '💡 You can now open files by double-clicking them in VS Code!',

            # Error messages
            'operation_cancelled_by_user': 'Operation cancelled by user.',
            'unexpected_error': 'An unexpected error occurred',
        },
        'es': {
            # Título y general
            'title': 'Configuración de Manejador de Archivos Predeterminado de VS Code',
            'subtitle': 'Herramienta de Configuración de VS Code para macOS',
            'starting': 'Iniciando...',
            'detecting_vscode': 'Detectando ubicación de VS Code...',
            'detecting_shell': 'Detectando shell y configurando PATH...',
            'selecting_profile': 'Seleccionando perfil de desarrollador...',
            'setting_associations': 'Configurando asociaciones de archivos...',
            'all_done': '✓ ¡Todas las operaciones completadas!',
            'completed': '¡Completado!',
            'vscode_location': 'Ubicación de VS Code',
            'vscode_found': 'VS Code encontrado',
            'use_this_location': '¿Desea usar esta ubicación? (S/n)',
            'vscode_not_found_or_custom': 'VS Code no encontrado o desea especificar una ubicación diferente.',
            'enter_vscode_path': 'Ingrese la ruta completa a VS Code (ej., /Applications/Visual Studio Code.app)',
            'or_quit': "o presione 'q' para salir.",
            'vscode_location_prompt': 'Ubicación de VS Code',
            'operation_cancelled': 'Operación cancelada.',
            'location_not_found': 'Ubicación no encontrada. Por favor ingrese una ruta válida.',
            'vscode_not_found_error': 'VS Code no encontrado. Por favor instale VS Code e intente nuevamente.',
            'shell_detected': 'Shell detectado',
            'path_config': 'Configuración de PATH',
            'path_config_question': '¿Desea agregar la herramienta de línea de comandos de VS Code (code) a PATH?',
            'shell': 'Shell',
            'config_file': 'Archivo de configuración',
            'add_to_path': '¿Agregar a PATH? (S/n)',
            'backup_created': 'Copia de seguridad creada',
            'vscode_cli_added': 'CLI de VS Code agregado a PATH',
            'vscode_cli_already_in_path': 'CLI de VS Code ya está en PATH.',
            'reload_terminal': 'Para activar los cambios, abra una nueva terminal o ejecute:',
            'source_command': 'source',
            'config_file_not_determined': 'No se pudo determinar el archivo de configuración.',
            'path_config_skipped': 'Configuración de PATH omitida.',
            'duti_not_found': '¡Herramienta duti no encontrada!',
            'duti_description': 'duti es necesario para configurar manejadores de archivos predeterminados en macOS.',
            'duti_install_command': 'Puede instalarse usando Homebrew: brew install duti',
            'install_duti_now': '¿Desea instalar duti ahora? (S/n)',
            'homebrew_not_found': '¡Homebrew no encontrado!',
            'install_homebrew_first': 'Por favor instale Homebrew primero: https://brew.sh',
            'installing_duti': 'Instalando duti...',
            'duti_installed': '¡duti instalado exitosamente!',
            'duti_install_failed': 'Instalación de duti falló.',
            'duti_required': 'Se requiere instalación de duti. Terminando proceso.',
            'cannot_continue_without_duti': 'No se puede continuar sin duti. Terminando proceso.',
            'profile_selection': 'Selección de Perfil de Desarrollador',
            'which_profile': '¿Qué perfil de desarrollador le queda mejor? (Ingrese número)',
            'extensions': 'extensiones',
            'common_files_info': 'Estos archivos comunes también se abrirán con VS Code en todos los perfiles:',
            'total_common_files': 'Total {count} tipos de archivos comunes',
            'your_choice': 'Su elección (1-{max})',
            'enter_valid_number': 'Por favor ingrese un número entre 1-{max}.',
            'enter_valid_number_only': 'Por favor ingrese un número válido.',
            'setting_file_associations': 'Configurando Asociaciones de Archivos...',
            'profile': 'Perfil',
            'total_file_types': 'Total {count} tipos de archivos a configurar',
            'file_types_set': '{success}/{total} tipos de archivos configurados exitosamente',
            'failed_file_types': 'Tipos de archivos fallidos ({count}):',
            'and_more': '... y {count} más',
            'setup_completed': '🎉 ¡Configuración Completada!',
            'successful_associations': 'Asociaciones Exitosas',
            'file_types': 'tipos de archivos',
            'final_message': '¡Ahora puede abrir archivos haciendo doble clic en ellos en VS Code!',
            'operation_cancelled_by_user': 'Operación cancelada por el usuario.',
            'unexpected_error': 'Ocurrió un error inesperado',
        },
        'de': {
            # Titel und allgemein
            'title': 'VS Code Standard-Dateihandler Einrichtung',
            'subtitle': 'VS Code Konfigurationstool für macOS',
            'starting': 'Wird gestartet...',
            'detecting_vscode': 'VS Code-Speicherort wird erkannt...',
            'detecting_shell': 'Shell wird erkannt und PATH wird konfiguriert...',
            'selecting_profile': 'Entwicklerprofil wird ausgewählt...',
            'setting_associations': 'Dateiverknüpfungen werden festgelegt...',
            'all_done': '✓ Alle Vorgänge abgeschlossen!',
            'completed': 'Abgeschlossen!',
            'vscode_location': 'VS Code-Speicherort',
            'vscode_found': 'VS Code gefunden',
            'use_this_location': 'Möchten Sie diesen Speicherort verwenden? (J/n)',
            'vscode_not_found_or_custom': 'VS Code nicht gefunden oder Sie möchten einen anderen Speicherort angeben.',
            'enter_vscode_path': 'Geben Sie den vollständigen Pfad zu VS Code ein (z.B. /Applications/Visual Studio Code.app)',
            'or_quit': "oder drücken Sie 'q' zum Beenden.",
            'vscode_location_prompt': 'VS Code-Speicherort',
            'operation_cancelled': 'Vorgang abgebrochen.',
            'location_not_found': 'Speicherort nicht gefunden. Bitte geben Sie einen gültigen Pfad ein.',
            'vscode_not_found_error': 'VS Code nicht gefunden. Bitte installieren Sie VS Code und versuchen Sie es erneut.',
            'shell_detected': 'Shell erkannt',
            'path_config': 'PATH-Konfiguration',
            'path_config_question': 'Möchten Sie das VS Code-Befehlszeilentool (code) zu PATH hinzufügen?',
            'shell': 'Shell',
            'config_file': 'Konfigurationsdatei',
            'add_to_path': 'Zu PATH hinzufügen? (J/n)',
            'backup_created': 'Sicherung erstellt',
            'vscode_cli_added': 'VS Code CLI zu PATH hinzugefügt',
            'vscode_cli_already_in_path': 'VS Code CLI bereits in PATH.',
            'reload_terminal': 'Um Änderungen zu aktivieren, öffnen Sie ein neues Terminal oder führen Sie aus:',
            'source_command': 'source',
            'config_file_not_determined': 'Konfigurationsdatei konnte nicht bestimmt werden.',
            'path_config_skipped': 'PATH-Konfiguration übersprungen.',
            'duti_not_found': 'duti-Tool nicht gefunden!',
            'duti_description': 'duti ist erforderlich, um Standard-Dateihandler auf macOS festzulegen.',
            'duti_install_command': 'Es kann mit Homebrew installiert werden: brew install duti',
            'install_duti_now': 'Möchten Sie duti jetzt installieren? (J/n)',
            'homebrew_not_found': 'Homebrew nicht gefunden!',
            'install_homebrew_first': 'Bitte installieren Sie zuerst Homebrew: https://brew.sh',
            'installing_duti': 'duti wird installiert...',
            'duti_installed': 'duti erfolgreich installiert!',
            'duti_install_failed': 'duti-Installation fehlgeschlagen.',
            'duti_required': 'duti-Installation erforderlich. Vorgang wird beendet.',
            'cannot_continue_without_duti': 'Kann ohne duti nicht fortfahren. Vorgang wird beendet.',
            'profile_selection': 'Entwicklerprofil-Auswahl',
            'which_profile': 'Welches Entwicklerprofil passt zu Ihnen? (Nummer eingeben)',
            'extensions': 'Erweiterungen',
            'common_files_info': 'Diese gemeinsamen Dateien werden auch in allen Profilen mit VS Code geöffnet:',
            'total_common_files': 'Insgesamt {count} gemeinsame Dateitypen',
            'your_choice': 'Ihre Wahl (1-{max})',
            'enter_valid_number': 'Bitte geben Sie eine Zahl zwischen 1-{max} ein.',
            'enter_valid_number_only': 'Bitte geben Sie eine gültige Zahl ein.',
            'setting_file_associations': 'Dateiverknüpfungen werden festgelegt...',
            'profile': 'Profil',
            'total_file_types': 'Insgesamt {count} Dateitypen festzulegen',
            'file_types_set': '{success}/{total} Dateitypen erfolgreich festgelegt',
            'failed_file_types': 'Fehlgeschlagene Dateitypen ({count}):',
            'and_more': '... und {count} weitere',
            'setup_completed': '🎉 Einrichtung abgeschlossen!',
            'successful_associations': 'Erfolgreiche Verknüpfungen',
            'file_types': 'Dateitypen',
            'final_message': 'Sie können jetzt Dateien durch Doppelklick in VS Code öffnen!',
            'operation_cancelled_by_user': 'Vorgang vom Benutzer abgebrochen.',
            'unexpected_error': 'Ein unerwarteter Fehler ist aufgetreten',
        },
        'fr': {
            # Titre et général
            'title': 'Configuration du Gestionnaire de Fichiers par Défaut de VS Code',
            'subtitle': 'Outil de Configuration de VS Code pour macOS',
            'starting': 'Démarrage...',
            'detecting_vscode': 'Détection de l\'emplacement de VS Code...',
            'detecting_shell': 'Détection du shell et configuration de PATH...',
            'selecting_profile': 'Sélection du profil de développeur...',
            'setting_associations': 'Configuration des associations de fichiers...',
            'all_done': '✓ Toutes les opérations terminées!',
            'completed': 'Terminé!',
            'vscode_location': 'Emplacement de VS Code',
            'vscode_found': 'VS Code trouvé',
            'use_this_location': 'Souhaitez-vous utiliser cet emplacement? (O/n)',
            'vscode_not_found_or_custom': 'VS Code non trouvé ou vous souhaitez spécifier un emplacement différent.',
            'enter_vscode_path': 'Entrez le chemin complet vers VS Code (ex., /Applications/Visual Studio Code.app)',
            'or_quit': "ou appuyez sur 'q' pour quitter.",
            'vscode_location_prompt': 'Emplacement de VS Code',
            'operation_cancelled': 'Opération annulée.',
            'location_not_found': 'Emplacement non trouvé. Veuillez entrer un chemin valide.',
            'vscode_not_found_error': 'VS Code non trouvé. Veuillez installer VS Code et réessayer.',
            'shell_detected': 'Shell détecté',
            'path_config': 'Configuration de PATH',
            'path_config_question': 'Souhaitez-vous ajouter l\'outil en ligne de commande de VS Code (code) à PATH?',
            'shell': 'Shell',
            'config_file': 'Fichier de configuration',
            'add_to_path': 'Ajouter à PATH? (O/n)',
            'backup_created': 'Sauvegarde créée',
            'vscode_cli_added': 'CLI de VS Code ajouté à PATH',
            'vscode_cli_already_in_path': 'CLI de VS Code déjà dans PATH.',
            'reload_terminal': 'Pour activer les modifications, ouvrez un nouveau terminal ou exécutez:',
            'source_command': 'source',
            'config_file_not_determined': 'Le fichier de configuration n\'a pas pu être déterminé.',
            'path_config_skipped': 'Configuration de PATH ignorée.',
            'duti_not_found': 'Outil duti non trouvé!',
            'duti_description': 'duti est requis pour définir les gestionnaires de fichiers par défaut sur macOS.',
            'duti_install_command': 'Il peut être installé avec Homebrew: brew install duti',
            'install_duti_now': 'Souhaitez-vous installer duti maintenant? (O/n)',
            'homebrew_not_found': 'Homebrew non trouvé!',
            'install_homebrew_first': 'Veuillez d\'abord installer Homebrew: https://brew.sh',
            'installing_duti': 'Installation de duti...',
            'duti_installed': 'duti installé avec succès!',
            'duti_install_failed': 'L\'installation de duti a échoué.',
            'duti_required': 'Installation de duti requise. Fin du processus.',
            'cannot_continue_without_duti': 'Impossible de continuer sans duti. Fin du processus.',
            'profile_selection': 'Sélection du Profil de Développeur',
            'which_profile': 'Quel profil de développeur vous correspond? (Entrez le numéro)',
            'extensions': 'extensions',
            'common_files_info': 'Ces fichiers communs s\'ouvriront également avec VS Code dans tous les profils:',
            'total_common_files': 'Total {count} types de fichiers communs',
            'your_choice': 'Votre choix (1-{max})',
            'enter_valid_number': 'Veuillez entrer un nombre entre 1-{max}.',
            'enter_valid_number_only': 'Veuillez entrer un nombre valide.',
            'setting_file_associations': 'Configuration des Associations de Fichiers...',
            'profile': 'Profil',
            'total_file_types': 'Total {count} types de fichiers à configurer',
            'file_types_set': '{success}/{total} types de fichiers configurés avec succès',
            'failed_file_types': 'Types de fichiers échoués ({count}):',
            'and_more': '... et {count} de plus',
            'setup_completed': '🎉 Configuration Terminée!',
            'successful_associations': 'Associations Réussies',
            'file_types': 'types de fichiers',
            'final_message': 'Vous pouvez maintenant ouvrir des fichiers en double-cliquant dessus dans VS Code!',
            'operation_cancelled_by_user': 'Opération annulée par l\'utilisateur.',
            'unexpected_error': 'Une erreur inattendue s\'est produite',
        },
        'ru': {
            # Заголовок и общее
            'title': 'Настройка Обработчика Файлов по Умолчанию VS Code',
            'subtitle': 'Инструмент Конфигурации VS Code для macOS',
            'starting': 'Запуск...',
            'detecting_vscode': 'Обнаружение расположения VS Code...',
            'detecting_shell': 'Обнаружение оболочки и настройка PATH...',
            'selecting_profile': 'Выбор профиля разработчика...',
            'setting_associations': 'Установка ассоциаций файлов...',
            'all_done': '✓ Все операции завершены!',
            'completed': 'Завершено!',
            'vscode_location': 'Расположение VS Code',
            'vscode_found': 'VS Code найден',
            'use_this_location': 'Хотите использовать это расположение? (Д/н)',
            'vscode_not_found_or_custom': 'VS Code не найден или вы хотите указать другое расположение.',
            'enter_vscode_path': 'Введите полный путь к VS Code (например, /Applications/Visual Studio Code.app)',
            'or_quit': "или нажмите 'q' для выхода.",
            'vscode_location_prompt': 'Расположение VS Code',
            'operation_cancelled': 'Операция отменена.',
            'location_not_found': 'Расположение не найдено. Пожалуйста, введите действительный путь.',
            'vscode_not_found_error': 'VS Code не найден. Пожалуйста, установите VS Code и попробуйте снова.',
            'shell_detected': 'Оболочка обнаружена',
            'path_config': 'Конфигурация PATH',
            'path_config_question': 'Хотите добавить инструмент командной строки VS Code (code) в PATH?',
            'shell': 'Оболочка',
            'config_file': 'Файл конфигурации',
            'add_to_path': 'Добавить в PATH? (Д/н)',
            'backup_created': 'Резервная копия создана',
            'vscode_cli_added': 'CLI VS Code добавлен в PATH',
            'vscode_cli_already_in_path': 'CLI VS Code уже в PATH.',
            'reload_terminal': 'Чтобы активировать изменения, откройте новый терминал или выполните:',
            'source_command': 'source',
            'config_file_not_determined': 'Не удалось определить файл конфигурации.',
            'path_config_skipped': 'Конфигурация PATH пропущена.',
            'duti_not_found': 'Инструмент duti не найден!',
            'duti_description': 'duti требуется для установки обработчиков файлов по умолчанию на macOS.',
            'duti_install_command': 'Его можно установить с помощью Homebrew: brew install duti',
            'install_duti_now': 'Хотите установить duti сейчас? (Д/н)',
            'homebrew_not_found': 'Homebrew не найден!',
            'install_homebrew_first': 'Пожалуйста, сначала установите Homebrew: https://brew.sh',
            'installing_duti': 'Установка duti...',
            'duti_installed': 'duti успешно установлен!',
            'duti_install_failed': 'Не удалось установить duti.',
            'duti_required': 'Требуется установка duti. Завершение процесса.',
            'cannot_continue_without_duti': 'Невозможно продолжить без duti. Завершение процесса.',
            'profile_selection': 'Выбор Профиля Разработчика',
            'which_profile': 'Какой профиль разработчика вам подходит? (Введите номер)',
            'extensions': 'расширения',
            'common_files_info': 'Эти общие файлы также будут открываться в VS Code во всех профилях:',
            'total_common_files': 'Всего {count} общих типов файлов',
            'your_choice': 'Ваш выбор (1-{max})',
            'enter_valid_number': 'Пожалуйста, введите число между 1-{max}.',
            'enter_valid_number_only': 'Пожалуйста, введите допустимое число.',
            'setting_file_associations': 'Установка Ассоциаций Файлов...',
            'profile': 'Профиль',
            'total_file_types': 'Всего {count} типов файлов для установки',
            'file_types_set': '{success}/{total} типов файлов успешно установлено',
            'failed_file_types': 'Неудачные типы файлов ({count}):',
            'and_more': '... и еще {count}',
            'setup_completed': '🎉 Настройка Завершена!',
            'successful_associations': 'Успешные Ассоциации',
            'file_types': 'типов файлов',
            'final_message': 'Теперь вы можете открывать файлы двойным щелчком в VS Code!',
            'operation_cancelled_by_user': 'Операция отменена пользователем.',
            'unexpected_error': 'Произошла неожиданная ошибка',
        },
        'ja': {
            # タイトルと一般
            'title': 'VS Codeデフォルトファイルハンドラー設定',
            'subtitle': 'macOS用VS Code設定ツール',
            'starting': '開始中...',
            'detecting_vscode': 'VS Codeの場所を検出中...',
            'detecting_shell': 'シェルを検出してPATHを設定中...',
            'selecting_profile': '開発者プロファイルを選択中...',
            'setting_associations': 'ファイル関連付けを設定中...',
            'all_done': '✓ すべての操作が完了しました!',
            'completed': '完了!',
            'vscode_location': 'VS Codeの場所',
            'vscode_found': 'VS Codeが見つかりました',
            'use_this_location': 'この場所を使用しますか? (Y/n)',
            'vscode_not_found_or_custom': 'VS Codeが見つからないか、別の場所を指定したいです。',
            'enter_vscode_path': 'VS Codeへのフルパスを入力してください（例：/Applications/Visual Studio Code.app）',
            'or_quit': "または 'q' を押して終了します。",
            'vscode_location_prompt': 'VS Codeの場所',
            'operation_cancelled': '操作がキャンセルされました。',
            'location_not_found': '場所が見つかりません。有効なパスを入力してください。',
            'vscode_not_found_error': 'VS Codeが見つかりません。VS Codeをインストールして再試行してください。',
            'shell_detected': 'シェルが検出されました',
            'path_config': 'PATH設定',
            'path_config_question': 'VS Codeコマンドラインツール（code）をPATHに追加しますか？',
            'shell': 'シェル',
            'config_file': '設定ファイル',
            'add_to_path': 'PATHに追加しますか? (Y/n)',
            'backup_created': 'バックアップが作成されました',
            'vscode_cli_added': 'VS Code CLIがPATHに追加されました',
            'vscode_cli_already_in_path': 'VS Code CLIはすでにPATHにあります。',
            'reload_terminal': '変更を有効にするには、新しいターミナルを開くか、次のコマンドを実行してください：',
            'source_command': 'source',
            'config_file_not_determined': '設定ファイルを特定できませんでした。',
            'path_config_skipped': 'PATH設定をスキップしました。',
            'duti_not_found': 'dutiツールが見つかりません!',
            'duti_description': 'dutiはmacOSでデフォルトのファイルハンドラーを設定するために必要です。',
            'duti_install_command': 'Homebrewを使用してインストールできます：brew install duti',
            'install_duti_now': '今すぐdutiをインストールしますか? (Y/n)',
            'homebrew_not_found': 'Homebrewが見つかりません!',
            'install_homebrew_first': '最初にHomebrewをインストールしてください：https://brew.sh',
            'installing_duti': 'dutiをインストール中...',
            'duti_installed': 'dutiが正常にインストールされました!',
            'duti_install_failed': 'dutiのインストールに失敗しました。',
            'duti_required': 'dutiのインストールが必要です。プロセスを終了します。',
            'cannot_continue_without_duti': 'dutiなしでは続行できません。プロセスを終了します。',
            'profile_selection': '開発者プロファイル選択',
            'which_profile': 'どの開発者プロファイルが適していますか？（番号を入力）',
            'extensions': '拡張子',
            'common_files_info': 'これらの一般的なファイルもすべてのプロファイルでVS Codeで開きます：',
            'total_common_files': '合計 {count} 個の一般的なファイルタイプ',
            'your_choice': 'あなたの選択 (1-{max})',
            'enter_valid_number': '1-{max}の間の数字を入力してください。',
            'enter_valid_number_only': '有効な数字を入力してください。',
            'setting_file_associations': 'ファイル関連付けを設定中...',
            'profile': 'プロファイル',
            'total_file_types': '設定する合計 {count} 個のファイルタイプ',
            'file_types_set': '{success}/{total} 個のファイルタイプが正常に設定されました',
            'failed_file_types': '失敗したファイルタイプ ({count}):',
            'and_more': '... および他 {count} 個',
            'setup_completed': '🎉 設定完了!',
            'successful_associations': '成功した関連付け',
            'file_types': 'ファイルタイプ',
            'final_message': 'ダブルクリックしてVS Codeでファイルを開けるようになりました！',
            'operation_cancelled_by_user': 'ユーザーによって操作がキャンセルされました。',
            'unexpected_error': '予期しないエラーが発生しました',
        },
        'ar': {
            # العنوان والعام
            'title': 'إعداد معالج الملفات الافتراضي لـ VS Code',
            'subtitle': 'أداة تكوين VS Code لنظام macOS',
            'starting': 'جاري البدء...',
            'detecting_vscode': 'جاري اكتشاف موقع VS Code...',
            'detecting_shell': 'جاري اكتشاف الشل وتكوين PATH...',
            'selecting_profile': 'جاري اختيار ملف المطور...',
            'setting_associations': 'جاري تعيين ارتباطات الملفات...',
            'all_done': '✓ اكتملت جميع العمليات!',
            'completed': 'اكتمل!',
            'vscode_location': 'موقع VS Code',
            'vscode_found': 'تم العثور على VS Code',
            'use_this_location': 'هل تريد استخدام هذا الموقع؟ (ن/ل)',
            'vscode_not_found_or_custom': 'لم يتم العثور على VS Code أو تريد تحديد موقع مختلف.',
            'enter_vscode_path': 'أدخل المسار الكامل إلى VS Code (مثال: /Applications/Visual Studio Code.app)',
            'or_quit': "أو اضغط 'q' للخروج.",
            'vscode_location_prompt': 'موقع VS Code',
            'operation_cancelled': 'تم إلغاء العملية.',
            'location_not_found': 'لم يتم العثور على الموقع. الرجاء إدخال مسار صحيح.',
            'vscode_not_found_error': 'لم يتم العثور على VS Code. الرجاء تثبيت VS Code وحاول مرة أخرى.',
            'shell_detected': 'تم اكتشاف الشل',
            'path_config': 'تكوين PATH',
            'path_config_question': 'هل تريد إضافة أداة سطر الأوامر VS Code (code) إلى PATH؟',
            'shell': 'الشل',
            'config_file': 'ملف التكوين',
            'add_to_path': 'إضافة إلى PATH؟ (ن/ل)',
            'backup_created': 'تم إنشاء نسخة احتياطية',
            'vscode_cli_added': 'تمت إضافة VS Code CLI إلى PATH',
            'vscode_cli_already_in_path': 'VS Code CLI موجود بالفعل في PATH.',
            'reload_terminal': 'لتفعيل التغييرات، افتح محطة طرفية جديدة أو قم بتشغيل:',
            'source_command': 'source',
            'config_file_not_determined': 'تعذر تحديد ملف التكوين.',
            'path_config_skipped': 'تم تخطي تكوين PATH.',
            'duti_not_found': 'لم يتم العثور على أداة duti!',
            'duti_description': 'duti مطلوب لتعيين معالجات الملفات الافتراضية على macOS.',
            'duti_install_command': 'يمكن تثبيته باستخدام Homebrew: brew install duti',
            'install_duti_now': 'هل تريد تثبيت duti الآن؟ (ن/ل)',
            'homebrew_not_found': 'لم يتم العثور على Homebrew!',
            'install_homebrew_first': 'الرجاء تثبيت Homebrew أولاً: https://brew.sh',
            'installing_duti': 'جاري تثبيت duti...',
            'duti_installed': 'تم تثبيت duti بنجاح!',
            'duti_install_failed': 'فشل تثبيت duti.',
            'duti_required': 'تثبيت duti مطلوب. إنهاء العملية.',
            'cannot_continue_without_duti': 'لا يمكن المتابعة بدون duti. إنهاء العملية.',
            'profile_selection': 'اختيار ملف المطور',
            'which_profile': 'أي ملف مطور يناسبك؟ (أدخل الرقم)',
            'extensions': 'ملحقات',
            'common_files_info': 'ستفتح هذه الملفات الشائعة أيضًا باستخدام VS Code في جميع الملفات الشخصية:',
            'total_common_files': 'إجمالي {count} أنواع ملفات شائعة',
            'your_choice': 'اختيارك (1-{max})',
            'enter_valid_number': 'الرجاء إدخال رقم بين 1-{max}.',
            'enter_valid_number_only': 'الرجاء إدخال رقم صحيح.',
            'setting_file_associations': 'جاري تعيين ارتباطات الملفات...',
            'profile': 'الملف الشخصي',
            'total_file_types': 'إجمالي {count} أنواع ملفات لتعيينها',
            'file_types_set': '{success}/{total} أنواع ملفات تم تعيينها بنجاح',
            'failed_file_types': 'أنواع الملفات الفاشلة ({count}):',
            'and_more': '... و {count} المزيد',
            'setup_completed': '🎉 اكتمل الإعداد!',
            'successful_associations': 'الارتباطات الناجحة',
            'file_types': 'أنواع الملفات',
            'final_message': 'يمكنك الآن فتح الملفات بالنقر المزدوج عليها في VS Code!',
            'operation_cancelled_by_user': 'تم إلغاء العملية بواسطة المستخدم.',
            'unexpected_error': 'حدث خطأ غير متوقع',
        }
    }

    def __init__(self):
        """Sistem dilini tespit et ve uygun dili seç."""
        self.lang = self._detect_language()

    def _detect_language(self):
        """Sistem dilini tespit et."""
        try:
            # macOS locale'ini al
            system_locale = locale.getdefaultlocale()[0]

            if not system_locale:
                return 'en'

            # Dil kodunu al (ilk 2 karakter)
            lang_code = system_locale[:2].lower()

            # Desteklenen diller
            supported_langs = {
                'tr': 'tr',  # Türkçe
                'en': 'en',  # İngilizce
                'es': 'es',  # İspanyolca
                'de': 'de',  # Almanca
                'fr': 'fr',  # Fransızca
                'ru': 'ru',  # Rusça
                'ja': 'ja',  # Japonca
                'ar': 'ar',  # Arapça
            }

            return supported_langs.get(lang_code, 'en')
        except:
            # Hata durumunda İngilizce
            return 'en'

    def get(self, key, **kwargs):
        """Lokalize mesaj al."""
        message = self.MESSAGES[self.lang].get(key, key)

        # Placeholder'ları değiştir
        if kwargs:
            try:
                message = message.format(**kwargs)
            except KeyError:
                pass

        return message

    def get_yes_no_options(self):
        """Evet/Hayır seçeneklerini döndür."""
        if self.lang == 'tr':
            return ['e', 'evet', 'yes', 'y', '']
        else:
            return ['y', 'yes', '', 'e', 'evet']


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
        self.loc = Localization()
        self.progress = ProgressBar(total_steps=5)

    def clear_screen(self):
        """Ekranı temizle."""
        os.system('clear' if os.name == 'posix' else 'cls')

    def print_header(self):
        """Başlık yazdır."""
        print("\n" + "=" * 60)
        print(f"  {self.loc.get('title')}")
        print(f"  {self.loc.get('subtitle')}")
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
        print(f"\n📍 {self.loc.get('vscode_location')}")
        print("-" * 60)

        auto_found = self.find_vscode()

        if auto_found:
            print(f"✓ {self.loc.get('vscode_found')}: {auto_found}")
            response = input(f"\n{self.loc.get('use_this_location')}: ").strip().lower()
            if response in self.loc.get_yes_no_options():
                return auto_found

        print(f"\n🔍 {self.loc.get('vscode_not_found_or_custom')}")
        print(self.loc.get('enter_vscode_path'))
        print(self.loc.get('or_quit'))

        while True:
            location = input(f"\n{self.loc.get('vscode_location_prompt')}: ").strip()

            if location.lower() == 'q':
                print(f"\n❌ {self.loc.get('operation_cancelled')}")
                sys.exit(0)

            if Path(location).exists():
                return location
            else:
                print(f"❌ {self.loc.get('location_not_found')}")

    def check_duti_installed(self):
        """duti kurulu mu kontrol et."""
        return shutil.which('duti') is not None

    def ask_install_duti(self):
        """Kullanıcıya duti kurulumu için sor."""
        print(f"\n⚠️  {self.loc.get('duti_not_found')}")
        print("-" * 60)
        print(self.loc.get('duti_description'))
        print(self.loc.get('duti_install_command'))

        response = input(f"\n{self.loc.get('install_duti_now')}: ").strip().lower()
        return response in self.loc.get_yes_no_options()

    def install_duti(self):
        """duti'yi Homebrew ile kur."""
        if not shutil.which('brew'):
            print(f"\n❌ {self.loc.get('homebrew_not_found')}")
            print(self.loc.get('install_homebrew_first'))
            return False

        print(f"\n⏳ {self.loc.get('installing_duti')}")
        try:
            subprocess.run(['brew', 'install', 'duti'], check=True)
            print(f"✓ {self.loc.get('duti_installed')}")
            return True
        except subprocess.CalledProcessError:
            print(f"❌ {self.loc.get('duti_install_failed')}")
            return False

    def ask_path_setup(self):
        """PATH'e ekleme yapılsın mı sor."""
        print(f"\n🛠️  {self.loc.get('path_config')}")
        print("-" * 60)
        print(self.loc.get('path_config_question'))
        print(f"{self.loc.get('shell')}: {self.shell_type}")
        print(f"{self.loc.get('config_file')}: {self.config_file}")

        response = input(f"\n{self.loc.get('add_to_path')}: ").strip().lower()
        return response in self.loc.get_yes_no_options()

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
            print(f"❌ {self.loc.get('config_file_not_determined')}")
            return False

        # Config dosyası yoksa oluştur
        if not self.config_file.exists():
            self.config_file.touch()

        # Yedek al
        backup = self.backup_config_file()
        if backup:
            print(f"✓ {self.loc.get('backup_created')}: {backup}")

        # Mevcut içeriği oku
        with open(self.config_file, 'r') as f:
            content = f.read()

        # Zaten eklenmişse uyar
        if self.VSCODE_CLI_PATH in content:
            print(f"ℹ️  {self.loc.get('vscode_cli_already_in_path')}")
            return True

        # PATH'e ekle
        path_entry = f'\n# VS Code CLI - Added by vscode-setup.py on {datetime.now().strftime("%Y-%m-%d")}\n'
        path_entry += f'export PATH="{self.VSCODE_CLI_PATH}:$PATH"\n'

        with open(self.config_file, 'a') as f:
            f.write(path_entry)

        print(f"✓ {self.loc.get('vscode_cli_added')}: {self.config_file}")
        print(f"ℹ️  {self.loc.get('reload_terminal')}:")
        print(f"   {self.loc.get('source_command')} {self.config_file}")

        return True

    def show_profile_menu(self):
        """Meslek profili seçim menüsünü göster."""
        print(f"\n👤 {self.loc.get('profile_selection')}")
        print("-" * 60)
        print(f"{self.loc.get('which_profile')}\n")

        profiles = list(self.DEVELOPER_PROFILES.items())
        for idx, (key, profile) in enumerate(profiles, 1):
            ext_count = len(profile['extensions'])
            print(f"  {idx:2d}. {profile['name']:<40} ({ext_count} {self.loc.get('extensions')})")

        print(f"\n  {self.loc.get('common_files_info')}:")
        print(f"  {', '.join(self.COMMON_EXTENSIONS[:10])}...")
        print(f"  ({self.loc.get('total_common_files', count=len(self.COMMON_EXTENSIONS))})")

        while True:
            try:
                choice = input(f"\n{self.loc.get('your_choice', max=len(profiles))}: ").strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(profiles):
                    return profiles[choice_num - 1][0]
                else:
                    print(f"❌ {self.loc.get('enter_valid_number', max=len(profiles))}")
            except ValueError:
                print(f"❌ {self.loc.get('enter_valid_number_only')}")

    def set_file_associations(self, profile_key):
        """Seçilen profile göre dosya ilişkilendirmelerini ayarla."""
        profile = self.DEVELOPER_PROFILES[profile_key]
        extensions = profile['extensions'] + self.COMMON_EXTENSIONS

        print(f"\n⚙️  {self.loc.get('setting_file_associations')}")
        print(f"{self.loc.get('profile')}: {profile['name']}")
        print(f"{self.loc.get('total_file_types', count=len(extensions))}\n")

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
                    capture_output=True
                )
                success_count += 1
            except subprocess.CalledProcessError:
                failed.append(ext)

            # Küçük bir gecikme (duti'ye zaman tanı)
            time.sleep(0.05)

        print(f"\r  [100%] {self.loc.get('completed')}{' ' * 30}")
        print(f"\n✓ {self.loc.get('file_types_set', success=success_count, total=len(extensions))}")

        if failed:
            print(f"\n⚠️  {self.loc.get('failed_file_types', count=len(failed))}:")
            for ext in failed[:5]:  # İlk 5'ini göster
                print(f"  - {ext}")
            if len(failed) > 5:
                print(f"  {self.loc.get('and_more', count=len(failed) - 5)}")

        return success_count, failed

    def run(self):
        """Ana çalıştırma fonksiyonu."""
        self.clear_screen()
        self.print_header()

        # Adım 1: Başlangıç
        self.progress.show(self.loc.get('starting'))
        time.sleep(0.5)

        # Adım 2: VS Code lokasyonu
        self.progress.advance(self.loc.get('detecting_vscode'))
        self.vscode_path = self.ask_vscode_location()

        if not self.vscode_path:
            print(f"\n❌ {self.loc.get('vscode_not_found_error')}")
            sys.exit(1)

        # Adım 3: Shell tespit ve PATH
        self.progress.advance(self.loc.get('detecting_shell'))
        self.shell_type = self.detect_shell()
        self.config_file = self.get_config_file()

        print(f"\n✓ {self.loc.get('shell_detected')}: {self.shell_type}")

        if self.ask_path_setup():
            self.add_to_path()
        else:
            print(f"ℹ️  {self.loc.get('path_config_skipped')}")

        # duti kontrolü
        if not self.check_duti_installed():
            if self.ask_install_duti():
                if not self.install_duti():
                    print(f"\n❌ {self.loc.get('duti_required')}")
                    sys.exit(1)
            else:
                print(f"\n❌ {self.loc.get('cannot_continue_without_duti')}")
                sys.exit(1)

        # Adım 4: Meslek profili seçimi
        self.progress.advance(self.loc.get('selecting_profile'))
        profile_key = self.show_profile_menu()
        profile_name = self.DEVELOPER_PROFILES[profile_key]['name']

        # Adım 5: Dosya ilişkilendirmeleri
        self.progress.advance(self.loc.get('setting_associations'))
        success_count, failed = self.set_file_associations(profile_key)

        # Tamamlandı
        self.progress.show(self.loc.get('all_done'))

        print("\n" + "=" * 60)
        print(f"  {self.loc.get('setup_completed')}")
        print("=" * 60)
        print(f"{self.loc.get('profile')}: {profile_name}")
        print(f"VS Code {self.loc.get('vscode_location')}: {self.vscode_path}")
        print(f"{self.loc.get('successful_associations')}: {success_count} {self.loc.get('file_types')}")
        print(f"\n{self.loc.get('final_message')}")
        print()


def main():
    """Ana giriş noktası."""
    try:
        setup = VSCodeSetup()
        setup.run()
    except KeyboardInterrupt:
        loc = Localization()
        print(f"\n\n⚠️  {loc.get('operation_cancelled_by_user')}")
        sys.exit(0)
    except Exception as e:
        loc = Localization()
        print(f"\n❌ {loc.get('unexpected_error')}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
