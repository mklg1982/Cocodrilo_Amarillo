from core.i18n import TranslationManager


class Translator:

    def __init__(self):
        self._manager = TranslationManager()


    def __call__(self, key, **kwargs):

        return self._manager.translate(
            key,
            **kwargs
        )


    @property
    def language(self):

        return self._manager.language


    def set_language(self, language):

        self._manager.set_language(language)


    def available_languages(self):

        return self._manager.available_languages()


tr = Translator()
