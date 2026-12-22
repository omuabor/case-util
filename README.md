# case-util

A fast, zero-dependency command-line utility for converting text cases, transforming clipboard text, piping streams, and batch-renaming files.

## Download (No Python Required)
Download the standalone executable for your OS from the **Releases** tab on the right side of this GitHub page:
- **Windows:** `case-util-windows.exe`
- **macOS:** `case-util-macos`

### macOS Quick Setup
Because this binary is unsigned, macOS blocks downloaded executables on first run. After downloading, open Terminal in your Downloads folder and run:
```bash
chmod +x case-util-macos
xattr -d com.apple.quarantine case-util-macos
sudo mv case-util-macos /usr/local/bin/case-util
```
You can now run `case-util` from any folder.

### Windows Quick Setup
Download `case-util-windows.exe`, rename it to `case-util.exe`, and run it from PowerShell or Command Prompt (or move it into a folder on your Windows `PATH`):
```powershell
.\case-util.exe --snake "Hello World"
```
*(If Windows SmartScreen shows a warning on first run, click **More info** -> **Run anyway**.)*

## Usage Examples

### Case Conversions
```bash
case-util --upper "hello world"        # HELLO WORLD
case-util --lower "HELLO WORLD"        # hello world
case-util --title "the quick brown"    # The Quick Brown
case-util --snake "UserProfileID"      # user_profile_id
case-util --camel "user_profile_id"    # userProfileId
case-util --pascal "user-profile-id"   # UserProfileId
case-util --kebab "UserProfileID"      # user-profile-id
case-util --constant "apiBaseUrl"      # API_BASE_URL
case-util --slug "Café Déjà Vu! 2026"  # cafe-deja-vu-2026

# Read from clipboard, convert to kebab-case, and copy back to clipboard
case-util --kebab --paste --copy

# Pipe text from another command
echo "Messy Title String" | case-util --snake

case-util --kebab --rename "My Final Resume.pdf" "Cover Letter.docx"
# Renamed: My Final Resume.pdf -> my-final-resume.pdf
# Renamed: Cover Letter.docx -> cover-letter.docx
```

## License
Copyright (c) 2026 Evioghene Omuabor. All Rights Reserved.  
Compiled binaries are free to download and run. Copying, modifying, or redistributing the source code is prohibited without written permission. See [LICENSE](LICENSE) for full terms.





