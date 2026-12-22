# case-util

A fast, zero-dependency command-line utility for converting text cases, transforming clipboard text, piping streams, and batch-renaming files.

## Download (No Python Required)
Download the standalone executable for your OS from the **[Releases Page](https://github.com/omuabor)**:
- **Windows:** `case-util-windows.exe`
- **macOS:** `case-util-macos`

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
Copyright (c) 2026 [Your Name]. All Rights Reserved.  
Compiled binaries are free to download and run. Copying, modifying, or redistributing the source code is prohibited without written permission. See [LICENSE](LICENSE) for full terms.





