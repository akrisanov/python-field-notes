# https://docs.sqlalchemy.org/en/20/core/reflection.html

from sqlalchemy import MetaData, Table, create_engine, select


def main():
    engine = create_engine("sqlite:///file:Chinook.sqlite?mode=ro&uri=true")
    try:
        with engine.connect() as connection:
            metadata = MetaData()
            Table("Artist", metadata, autoload_with=connection)
            album = Table("Album", metadata, autoload_with=connection)
            print(album.columns.keys())
            print(album.foreign_keys)

            # A foreign key can also be declared with ForeignKeyConstraint:
            # album.append_constraint(
            #     ForeignKeyConstraint(["ArtistId"], ["Artist.ArtistId"])
            # )
            # Reflect the rest of the database to query another table.
            metadata.reflect(bind=connection)
            playlist = metadata.tables["Playlist"]
            query = select(playlist).order_by(playlist.c.PlaylistId).limit(10)
            for row in connection.execute(query):
                print(row)
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
