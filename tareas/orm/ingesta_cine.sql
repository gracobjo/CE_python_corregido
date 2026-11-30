USE cine;

CREATE TEMPORARY TABLE staging (
    TITULO VARCHAR(150),
    DIRECTOR VARCHAR(100),
    ANO_CREACION INT,
    GENERO VARCHAR(50),
    DURACION INT
);

INSERT INTO staging (TITULO, DIRECTOR, ANO_CREACION, GENERO, DURACION) VALUES
('El padrino', 'Francis Ford Coppola', 1972, 'Drama', 175),
('Pulp Fiction', 'Quentin Tarantino', 1994, 'Crimen', 154),
('El caballero oscuro', 'Christopher Nolan', 2008, 'Acción', 152),
('La lista de Schindler', 'Steven Spielberg', 1993, 'Drama', 195),
('Forrest Gump', 'Robert Zemeckis', 1994, 'Drama', 142),
('Origen', 'Christopher Nolan', 2010, 'Ciencia ficción', 148),
('Matrix', 'Lana Wachowski', 1999, 'Ciencia ficción', 136),
('El club de la lucha', 'David Fincher', 1999, 'Drama', 139),
('Gladiator', 'Ridley Scott', 2000, 'Acción', 155),
('Titanic', 'James Cameron', 1997, 'Romance', 195),
('Parque Jurásico', 'Steven Spielberg', 1993, 'Aventura', 127),
('El silencio de los corderos', 'Jonathan Demme', 1991, 'Thriller', 118),
('Alien, el octavo pasajero', 'Ridley Scott', 1979, 'Terror', 117),
('Regreso al futuro', 'Robert Zemeckis', 1985, 'Ciencia ficción', 116),
('El viaje de Chihiro', 'Hayao Miyazaki', 2001, 'Animación', 125),
('Parásitos', 'Bong Joon-ho', 2019, 'Thriller', 132),
('Interstellar', 'Christopher Nolan', 2014, 'Ciencia ficción', 169),
('El laberinto del fauno', 'Guillermo del Toro', 2006, 'Fantasía', 118),
('Ocho apellidos vascos', 'Emilio Martínez-Lázaro', 2014, 'Comedia', 98),
('Mar adentro', 'Alejandro Amenábar', 2004, 'Drama', 125),
('Todo sobre mi madre', 'Pedro Almodóvar', 1999, 'Drama', 101),
('Toy Story', 'John Lasseter', 1995, 'Animación', 81),
('Se7en', 'David Fincher', 1995, 'Thriller', 127),
('Los otros', 'Alejandro Amenábar', 2001, 'Terror', 104);

INSERT IGNORE INTO generos (NOMBRE)
SELECT DISTINCT GENERO FROM staging;

INSERT INTO peliculas (TITULO, DIRECTOR, ANO_CREACION, id_genero, DURACION)
SELECT s.TITULO, s.DIRECTOR, s.ANO_CREACION, g.id_genero, s.DURACION
FROM staging s
JOIN generos g ON g.NOMBRE = s.GENERO;

DROP TEMPORARY TABLE staging;
