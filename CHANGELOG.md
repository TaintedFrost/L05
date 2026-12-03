# Changelog

## v2.0

### Summary
This version includes small but important updates to the library. Users who validate passwords, emails, or count vowels will find changes that improve accuracy and clarity. These updates are suitable for developers who use the library in their projects.

### Added
- **No new features added** in this version. The changes focus on refining existing functionality rather than introducing new capabilities.

### Changed
- **Password length check remains unchanged**. The function `check_password` still requires passwords to be at least 10 characters long. This means a password like "abcdefghij" will still pass, while "abcdefghi" will fail. (#1)

- **Vowel counting now includes uppercase letters**. The function `count_vowels` now counts both lowercase and uppercase vowels. For example, the text "AEIOUaeiou" will now return 10, whereas it previously returned 5. (#3)

- **Email validation remains the same**. The function `is_valid_email` still checks that an email contains both an "@" and a ".". An email like "test@example.com" will still be considered valid, while "test@example" will not. (#2)

### Upgrade notes
- none
