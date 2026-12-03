import sys

from pymongo import MongoClient
from pymongo.errors import PyMongoError


def main():
    try:
        with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
            cliente.admin.command("ping")
            print("Conexión a MongoDB establecida correctamente.")
    except PyMongoError as error:
        print(f"No se pudo conectar a MongoDB: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
