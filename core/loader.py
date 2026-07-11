from pathlib import Path


class Loader:
    """
    Gestiona las rutas de todos los recursos de la aplicación.
    """

    if getattr(sys, "frozen", False):

        _ROOT = Path(sys._MEIPASS)

    else:

        _ROOT = Path(__file__).resolve().parent.parent

    # ---------------------------------------------------------

    @classmethod
    def root(cls) -> Path:
        return cls._ROOT

    # ---------------------------------------------------------

    @classmethod
    def resource(cls, *parts) -> Path:
        """
        Devuelve cualquier recurso de la aplicación.
        """

        return cls._ROOT.joinpath(*parts)

    # ---------------------------------------------------------

    @classmethod
    def image(cls, filename: str) -> str:
        """
        Devuelve una imagen.
        """

        return str(cls.resource("imagenes", filename))

    # ---------------------------------------------------------

    @classmethod
    def kv(cls, filename: str) -> str:
        """
        Devuelve un archivo KV en formato str.
        """

        return str(cls.resource("kv", filename))

    # ---------------------------------------------------------

    @classmethod
    def language(cls, filename: str) -> Path:
        """
        Devuelve un JSON de idioma.
        """

        if not filename.endswith(".json"):
            filename += ".json"

        return cls.resource("idiomas", filename)

    # ---------------------------------------------------------

    @classmethod
    def font(cls, filename: str) -> str:
        """
        Devuelve una fuente TTF/OTF.
        """

        return str(
            cls.resource(
                "fuentes",
                filename
            )
        )
