import json
import locale

from core.loader import Loader


class TranslationManager:

    def __init__(self):

        self.language = None

        self._default = {}
        self._current = {}

        self.reload()

    # ---------------------------------------------------------

    def detect_language(self):

        try:

            lang = locale.getlocale()[0]

            if lang:
                return lang

        except Exception:
            pass

        return "es_ES"

    # ---------------------------------------------------------

    def available_languages(self):

        idiomas = []

        folder = Loader.resource("idiomas")

        if not folder.exists():
            return idiomas

        for file in folder.glob("*.json"):

            idiomas.append(file.stem)

        idiomas.sort()

        return idiomas

    # ---------------------------------------------------------

    def set_language(self, language):

        self.language = language

        self.reload()

    # ---------------------------------------------------------

    def reload(self):

        self._default = self._load_language("es_ES")

        if self.language is None:
            self.language = self.detect_language()

        self._current = self._load_language(self.language)

        if not self._current:
            self._current = self._default
    # ---------------------------------------------------------

    def _load_language(self, language):

        candidates = []

        if "_" in language:

            candidates.append(language)

            candidates.append(language.split("_")[0])

        else:

            candidates.append(language)

        for candidate in candidates:

            file = Loader.language(candidate)

            if file.exists():

                with open(file, "r", encoding="utf8") as f:

                    return json.load(f)

        return {}

    # ---------------------------------------------------------

    def translate(self, key, **kwargs):

        value = self._find(self._current, key)

        if value is None:

            value = self._find(self._default, key)

        if value is None:

            return key

        if kwargs:

            try:
                value = value.format(**kwargs)

            except Exception:
                pass

        return value

    # ---------------------------------------------------------

    def _find(self, data, key):

        current = data

        for part in key.split("."):

            if not isinstance(current, dict):
                return None

            if part not in current:
                return None

            current = current[part]

        return current
