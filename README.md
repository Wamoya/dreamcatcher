# Dreamcatcher

> A tool for searching audio files by text.

## Requirements

- **US-01:** As a user, I want to be able to specify some keywords to search for in the audio files, so that I can find the audio files I want.

- **NFREQ-01:** The application should be able to handle large `.zip` files and extract audio files efficiently.
- **NFREQ-02:** The application must run 100% locally on the user's machine, to ensure privacy and security of the files being searched.
- **NFREQ-03:** The application should be able to handle various audio file formats, such as `.mp3`, `.wav`.
- **NFREQ-04:** The application should be able to handle different languages, to ensure accurate results.

## Roadmap

1. Develop a simple MVP that can search for keywords in audio files.
2. Support multiple audio files at the same time.
    - Output will be a folder containing...
        - a file listing the names of the audio files that contain the keywords, along with the timestamps of where the keywords were found in each audio file.
        - a file for each audio file, named after the audio file, containing its transcription.
3. Implement audio file extraction from `.zip` files.

## Decisions

### Develop a simple MVP that can search for keywords in audio files.

- I will use the `faster-whisper` library for speech recognition. I installed it in a separate virtual environment.
- I created a `/target/` folder to store the audio files. I added it to de `.gitignore` file to avoid committing large files to the repository and to prevent unintentionally leaking private audio files.
- For now, I will work with the `small` model of `faster-whisper`.
- 
