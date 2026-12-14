import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        usuarios = cliente["tienda"]["usuarios"]

        patron_email = (
            r"^[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*"
            r"@[A-Za-z0-9]+(?:[A-Za-z0-9-]*[A-Za-z0-9])?"
            r"(?:\.[A-Za-z0-9]+(?:[A-Za-z0-9-]*[A-Za-z0-9])?)*"
            r"\.[A-Za-z]{2,}\z"
        )

        print("\nUsuarios con email que cumple un formato básico ($regex):")
        for usuario in usuarios.find({"email": {"$regex": patron_email}}):
            pprint(usuario)

        print("=" * 150)
except PyMongoError as error:
    print(f"No se pudieron consultar los usuarios: {error}", file=sys.stderr)
    sys.exit(1)
