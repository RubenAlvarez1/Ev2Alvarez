-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 30-09-2025 a las 21:53:25
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `biblioteca`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_group`
--

INSERT INTO `auth_group` (`id`, `name`) VALUES
(2, 'Administrador'),
(1, 'Usuario comun');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_group_permissions`
--

INSERT INTO `auth_group_permissions` (`id`, `group_id`, `permission_id`) VALUES
(3, 1, 28),
(1, 1, 32),
(4, 1, 36),
(2, 1, 40),
(14, 2, 25),
(15, 2, 26),
(16, 2, 27),
(17, 2, 28),
(18, 2, 29),
(19, 2, 30),
(20, 2, 31),
(5, 2, 32),
(6, 2, 33),
(7, 2, 34),
(8, 2, 35),
(9, 2, 36),
(10, 2, 37),
(11, 2, 38),
(12, 2, 39),
(13, 2, 40);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Autor', 7, 'add_autor'),
(26, 'Can change Autor', 7, 'change_autor'),
(27, 'Can delete Autor', 7, 'delete_autor'),
(28, 'Can view Autor', 7, 'view_autor'),
(29, 'Can add Categoría', 8, 'add_categoria'),
(30, 'Can change Categoría', 8, 'change_categoria'),
(31, 'Can delete Categoría', 8, 'delete_categoria'),
(32, 'Can view Categoría', 8, 'view_categoria'),
(33, 'Can add Editorial', 9, 'add_editorial'),
(34, 'Can change Editorial', 9, 'change_editorial'),
(35, 'Can delete Editorial', 9, 'delete_editorial'),
(36, 'Can view Editorial', 9, 'view_editorial'),
(37, 'Can add Libro', 10, 'add_libro'),
(38, 'Can change Libro', 10, 'change_libro'),
(39, 'Can delete Libro', 10, 'delete_libro'),
(40, 'Can view Libro', 10, 'view_libro');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$JIjCis2OQrCdLpseeDNnUX$Hmty129eBgjGaHLtV13G7uyrlxYDHCXupQtWNlciq8Y=', '2025-09-30 18:24:13.919881', 1, 'admin', '', '', '', 1, 1, '2025-09-30 17:27:34.758007'),
(2, 'pbkdf2_sha256$600000$6zPeNTi4dkRq0z7xvGHznA$bEExuTHWZkZg/hIr5EFlpGv3C2orM1rxJY2TfUfEIMU=', '2025-09-30 18:49:06.764605', 0, 'ruben1', 'Ruben', 'Alvarez', '', 0, 1, '2025-09-30 18:48:12.418280'),
(3, 'pbkdf2_sha256$600000$Cc8ilJwJLUWUpO9dhNmVvA$71h3kX2+QcZvkovKNfxEtX6WOZMVwKVGQx3I9YFW8Pw=', '2025-09-30 19:50:12.277079', 1, 'admin1', '', '', '', 1, 1, '2025-09-30 18:51:02.348288'),
(4, 'pbkdf2_sha256$600000$RZ4C8fqoUp9tcPDkDZajd3$cdf2UTbVWkk/RgKLq/IQbb34lgYYK0mAOOuFfDpPpOY=', '2025-09-30 19:50:34.727324', 0, 'ma', 'm', 'a', 'a@gmail.com', 0, 1, '2025-09-30 19:26:00.000000');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_user_groups`
--

INSERT INTO `auth_user_groups` (`id`, `user_id`, `group_id`) VALUES
(1, 4, 2);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2025-09-30 19:33:02.977693', '1', 'Usuario comun', 1, '[{\"added\": {}}]', 3, 3),
(2, '2025-09-30 19:33:43.783882', '2', 'Administrador', 1, '[{\"added\": {}}]', 3, 3),
(3, '2025-09-30 19:50:22.036489', '4', 'ma', 2, '[{\"changed\": {\"fields\": [\"Groups\"]}}]', 4, 3);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(7, 'RubenApp', 'autor'),
(8, 'RubenApp', 'categoria'),
(9, 'RubenApp', 'editorial'),
(10, 'RubenApp', 'libro'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'RubenApp', '0001_initial', '2025-09-30 17:26:51.061823'),
(2, 'contenttypes', '0001_initial', '2025-09-30 17:26:51.111057'),
(3, 'auth', '0001_initial', '2025-09-30 17:26:51.977416'),
(4, 'admin', '0001_initial', '2025-09-30 17:26:52.191156'),
(5, 'admin', '0002_logentry_remove_auto_add', '2025-09-30 17:26:52.198659'),
(6, 'admin', '0003_logentry_add_action_flag_choices', '2025-09-30 17:26:52.205721'),
(7, 'contenttypes', '0002_remove_content_type_name', '2025-09-30 17:26:52.281596'),
(8, 'auth', '0002_alter_permission_name_max_length', '2025-09-30 17:26:52.372274'),
(9, 'auth', '0003_alter_user_email_max_length', '2025-09-30 17:26:52.386347'),
(10, 'auth', '0004_alter_user_username_opts', '2025-09-30 17:26:52.393383'),
(11, 'auth', '0005_alter_user_last_login_null', '2025-09-30 17:26:52.461923'),
(12, 'auth', '0006_require_contenttypes_0002', '2025-09-30 17:26:52.466950'),
(13, 'auth', '0007_alter_validators_add_error_messages', '2025-09-30 17:26:52.473758'),
(14, 'auth', '0008_alter_user_username_max_length', '2025-09-30 17:26:52.486759'),
(15, 'auth', '0009_alter_user_last_name_max_length', '2025-09-30 17:26:52.500228'),
(16, 'auth', '0010_alter_group_name_max_length', '2025-09-30 17:26:52.513817'),
(17, 'auth', '0011_update_proxy_permissions', '2025-09-30 17:26:52.521291'),
(18, 'auth', '0012_alter_user_first_name_max_length', '2025-09-30 17:26:52.537623'),
(19, 'sessions', '0001_initial', '2025-09-30 17:26:52.582602');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('qtqedoyfaoc3t2ne1cewx8sx3r0087c0', '.eJxVjEEOwiAQRe_C2hCkQMGle89AZgZGqgaS0q6Md7dNutDtf-_9t4iwLiWuPc9xSuIijDj9bgj0zHUH6QH13iS1uswTyl2RB-3y1lJ-XQ_376BAL1vtzZmDCxwCjoA2JYs606i8MWBIOSQE9oMHDcDEihhcVrzZpB3ZQXy-Bgg5Kg:1v3gMs:sucY5GyMkpeNN0dbfdtxdT6qyCRdKc1FnTGEhEtEZ3o', '2025-10-14 19:50:34.745202');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ruben_autor`
--

CREATE TABLE `ruben_autor` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `apellido` varchar(100) NOT NULL,
  `nacionalidad` varchar(50) NOT NULL,
  `fecha_nacimiento` date DEFAULT NULL,
  `biografia` longtext NOT NULL,
  `fecha_registro` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ruben_autor`
--

INSERT INTO `ruben_autor` (`id`, `nombre`, `apellido`, `nacionalidad`, `fecha_nacimiento`, `biografia`, `fecha_registro`) VALUES
(1, 'Gabriel', 'García Márquez', 'Colombiana', '1927-03-06', '', '2025-09-30 17:52:52.174007'),
(2, 'Isabel', 'Allende', 'Chilena', '1942-08-02', '', '2025-09-30 17:52:52.179437'),
(3, 'Mario', 'Vargas Llosa', 'Peruana', '1936-03-28', '', '2025-09-30 17:52:52.195402'),
(4, 'Jorge Luis', 'Borges', 'Argentina', '1899-08-24', '', '2025-09-30 17:52:52.200481'),
(5, 'Julio', 'Cortázar', 'Argentina', '1914-08-26', '', '2025-09-30 17:52:52.205307'),
(6, 'Miguel', 'de Cervantes', 'Española', '1547-09-29', '', '2025-09-30 17:52:52.210285'),
(7, 'Federico', 'García Lorca', 'Española', '1898-06-05', '', '2025-09-30 17:52:52.215344'),
(8, 'Pablo', 'Neruda', 'Chilena', '1904-07-12', '', '2025-09-30 17:52:52.220762'),
(9, 'Octavio', 'Paz', 'Mexicana', '1914-03-31', '', '2025-09-30 17:52:52.225908'),
(10, 'Carlos', 'Fuentes', 'Mexicana', '1928-11-11', '', '2025-09-30 17:52:52.231418'),
(11, 'Isaac', 'Asimov', 'Estadounidense', '1920-01-02', '', '2025-09-30 17:52:52.236832'),
(12, 'Arthur C.', 'Clarke', 'Británica', '1917-12-16', '', '2025-09-30 17:52:52.241922'),
(13, 'Ray', 'Bradbury', 'Estadounidense', '1920-08-22', '', '2025-09-30 17:52:52.246819'),
(14, 'Frank', 'Herbert', 'Estadounidense', '1920-10-08', '', '2025-09-30 17:52:52.251887'),
(15, 'George', 'Orwell', 'Británica', '1903-06-25', '', '2025-09-30 17:52:52.256956'),
(16, 'Aldous', 'Huxley', 'Británica', '1894-07-26', '', '2025-09-30 17:52:52.262367'),
(17, 'Ernest', 'Hemingway', 'Estadounidense', '1899-07-21', '', '2025-09-30 17:52:52.267664'),
(18, 'Virginia', 'Woolf', 'Británica', '1882-01-25', '', '2025-09-30 17:52:52.272946'),
(19, 'Jane', 'Austen', 'Británica', '1775-12-16', '', '2025-09-30 17:52:52.278160'),
(20, 'Charles', 'Dickens', 'Británica', '1812-02-07', '', '2025-09-30 17:52:52.283158'),
(21, 'William', 'Shakespeare', 'Británica', '1564-04-26', '', '2025-09-30 17:52:52.288120'),
(22, 'Leo', 'Tolstoy', 'Rusa', '1828-09-09', '', '2025-09-30 17:52:52.295819'),
(23, 'Fyodor', 'Dostoevsky', 'Rusa', '1821-11-11', '', '2025-09-30 17:52:52.300946'),
(24, 'Albert', 'Einstein', 'Alemana', '1879-03-14', '', '2025-09-30 17:52:52.306359'),
(25, 'Stephen', 'Hawking', 'Británica', '1942-01-08', '', '2025-09-30 17:52:52.311612'),
(26, 'Juan', 'Rulfo', 'Mexicana', '1917-05-16', '', '2025-09-30 17:52:52.317096'),
(27, 'Carlos', 'Ruiz Zafón', 'Español', '1964-09-25', '', '2025-09-30 19:11:31.069206');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ruben_categoria`
--

CREATE TABLE `ruben_categoria` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` longtext NOT NULL,
  `fecha_registro` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ruben_categoria`
--

INSERT INTO `ruben_categoria` (`id`, `nombre`, `descripcion`, `fecha_registro`) VALUES
(1, 'Ficción', 'Novelas y cuentos de ficción', '2025-09-30 17:52:52.061720'),
(2, 'Ciencia', 'Libros de ciencias exactas y naturales', '2025-09-30 17:52:52.067217'),
(3, 'Historia', 'Libros de historia mundial y local', '2025-09-30 17:52:52.080071'),
(4, 'Biografía', 'Biografías de personajes importantes', '2025-09-30 17:52:52.085129'),
(5, 'Tecnología', 'Libros sobre tecnología y programación', '2025-09-30 17:52:52.092749'),
(6, 'Filosofía', 'Obras filosóficas y de pensamiento', '2025-09-30 17:52:52.098118'),
(7, 'Literatura Clásica', 'Grandes obras de la literatura universal', '2025-09-30 17:52:52.103462'),
(8, 'Ciencia Ficción', 'Novelas de ciencia ficción y fantasía', '2025-09-30 17:52:52.108662'),
(9, 'Educación', 'Libros educativos y pedagógicos', '2025-09-30 17:52:52.113853'),
(10, 'Arte', 'Libros sobre arte, pintura y cultura', '2025-09-30 17:52:52.118888');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ruben_editorial`
--

CREATE TABLE `ruben_editorial` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(150) NOT NULL,
  `pais` varchar(50) NOT NULL,
  `año_fundacion` int(11) NOT NULL,
  `direccion` varchar(200) NOT NULL,
  `telefono` varchar(15) NOT NULL,
  `fecha_registro` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ruben_editorial`
--

INSERT INTO `ruben_editorial` (`id`, `nombre`, `pais`, `año_fundacion`, `direccion`, `telefono`, `fecha_registro`) VALUES
(1, 'Penguin Random House', 'Estados Unidos', 1927, '', '', '2025-09-30 17:52:52.123799'),
(2, 'Planeta', 'España', 1949, '', '', '2025-09-30 17:52:52.128940'),
(3, 'Santillana', 'España', 1960, '', '', '2025-09-30 17:52:52.133829'),
(4, 'Alfaguara', 'España', 1964, '', '', '2025-09-30 17:52:52.139060'),
(5, 'Anagrama', 'España', 1969, '', '', '2025-09-30 17:52:52.144145'),
(6, 'Tusquets', 'España', 1969, '', '', '2025-09-30 17:52:52.149197'),
(7, 'Cátedra', 'España', 1973, '', '', '2025-09-30 17:52:52.154536'),
(8, 'McGraw-Hill', 'Estados Unidos', 1888, '', '', '2025-09-30 17:52:52.159348'),
(9, 'Oxford University Press', 'Reino Unido', 1586, '', '', '2025-09-30 17:52:52.164134'),
(10, 'Editorial Crítica', 'España', 1976, '', '', '2025-09-30 17:52:52.169128');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ruben_libro`
--

CREATE TABLE `ruben_libro` (
  `isbn` varchar(13) NOT NULL,
  `titulo` varchar(200) NOT NULL,
  `año_publicacion` int(11) NOT NULL,
  `num_paginas` int(10) UNSIGNED NOT NULL CHECK (`num_paginas` >= 0),
  `idioma` varchar(5) NOT NULL,
  `archivo_pdf` varchar(100) NOT NULL,
  `portada` varchar(100) NOT NULL,
  `descripcion` longtext NOT NULL,
  `fecha_registro` datetime(6) NOT NULL,
  `autor_id` bigint(20) NOT NULL,
  `categoria_id` bigint(20) NOT NULL,
  `editorial_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `ruben_libro`
--

INSERT INTO `ruben_libro` (`isbn`, `titulo`, `año_publicacion`, `num_paginas`, `idioma`, `archivo_pdf`, `portada`, `descripcion`, `fecha_registro`, `autor_id`, `categoria_id`, `editorial_id`) VALUES
('9780060850523', 'Las Puertas de la Percepción', 1954, 79, 'en', '', '', 'Una excelente obra de Aldous Huxley. Las Puertas de la Percepción es considerado un clásico de la literatura.', '2025-09-30 17:52:52.570018', 16, 6, 1),
('9780060850524', 'Un Mundo Feliz', 1932, 311, 'en', '', '', 'Una excelente obra de Aldous Huxley. Un Mundo Feliz es considerado un clásico de la literatura.', '2025-09-30 17:52:52.418860', 16, 8, 1),
('9780060883287', 'La casa de los espíritus', 1982, 448, 'es', '', '', 'Una excelente obra de Isabel Allende. La casa de los espíritus es considerado un clásico de la literatura.', '2025-09-30 17:52:52.339026', 2, 1, 2),
('9780060929879', 'Rebelión en la Granja', 1945, 112, 'en', '', '', 'Una excelente obra de George Orwell. Rebelión en la Granja es considerado un clásico de la literatura.', '2025-09-30 17:52:52.564571', 15, 1, 1),
('9780099518471', 'Mrs. Dalloway', 1925, 194, 'en', '', '', 'Una excelente obra de Virginia Woolf. Mrs. Dalloway es considerado un clásico de la literatura.', '2025-09-30 17:52:52.553715', 18, 7, 9),
('9780099908401', 'Al Faro', 1927, 209, 'en', '', '', 'Una excelente obra de Virginia Woolf. Al Faro es considerado un clásico de la literatura.', '2025-09-30 17:52:52.460654', 18, 7, 9),
('9780140449242', 'El Quijote de la Mancha', 1605, 863, 'es', '', '', 'Una excelente obra de Miguel de Cervantes. El Quijote de la Mancha es considerado un clásico de la literatura.', '2025-09-30 17:52:52.358356', 6, 7, 7),
('9780141182605', 'Emma', 1815, 474, 'en', '', '', 'Una excelente obra de Jane Austen. Emma es considerado un clásico de la literatura.', '2025-09-30 17:52:52.525395', 19, 7, 1),
('9780141182803', 'Orgullo y Prejuicio', 1813, 432, 'en', '', '', 'Una excelente obra de Jane Austen. Orgullo y Prejuicio es considerado un clásico de la literatura.', '2025-09-30 17:52:52.363643', 19, 7, 1),
('9780141439518', 'Oliver Twist', 1838, 424, 'en', '', '', 'Una excelente obra de Charles Dickens. Oliver Twist es considerado un clásico de la literatura.', '2025-09-30 17:52:52.384266', 20, 7, 1),
('9780141439600', 'David Copperfield', 1850, 882, 'en', '', '', 'Una excelente obra de Charles Dickens. David Copperfield es considerado un clásico de la literatura.', '2025-09-30 17:52:52.548571', 20, 7, 1),
('9780307387080', 'Cien años de soledad', 1967, 417, 'es', '', '', 'Una excelente obra de Gabriel García Márquez. Cien años de soledad es considerado un clásico de la literatura.', '2025-09-30 17:52:52.327038', 1, 1, 1),
('9780345350497', 'Cita con Rama', 1973, 301, 'en', '', '', 'Una excelente obra de Arthur C. Clarke. Cita con Rama es considerado un clásico de la literatura.', '2025-09-30 17:52:52.514778', 12, 8, 1),
('9780345391803', '2001: Una Odisea del Espacio', 1968, 297, 'en', '', '', 'Una excelente obra de Arthur C. Clarke. 2001: Una Odisea del Espacio es considerado un clásico de la literatura.', '2025-09-30 17:52:52.397519', 12, 8, 1),
('9780374530532', 'Conversación en La Catedral', 1969, 728, 'es', '', '', 'Una excelente obra de Mario Vargas Llosa. Conversación en La Catedral es considerado un clásico de la literatura.', '2025-09-30 17:52:52.345536', 3, 1, 4),
('9780441172719', 'Dune', 1965, 688, 'en', '', '', 'Una excelente obra de Frank Herbert. Dune es considerado un clásico de la literatura.', '2025-09-30 17:52:52.408567', 14, 8, 1),
('9780452284234', '1984', 1949, 328, 'en', 'documentos/1984.pdf', 'portadas/1984.jpg', 'Una excelente obra de George Orwell. 1984 es considerado un clásico de la literatura.', '2025-09-30 17:52:52.413689', 15, 8, 1),
('9780486284729', 'Hamlet', 1603, 342, 'en', '', '', 'Una excelente obra de William Shakespeare. Hamlet es considerado un clásico de la literatura.', '2025-09-30 17:52:52.368757', 21, 7, 9),
('9780486411088', 'Los Hermanos Karamazov', 1880, 824, 'en', '', '', 'Una excelente obra de Fyodor Dostoevsky. Los Hermanos Karamazov es considerado un clásico de la literatura.', '2025-09-30 17:52:52.541004', 23, 7, 9),
('9780486411095', 'Crimen y Castigo', 1866, 671, 'en', '', '', 'Una excelente obra de Fyodor Dostoevsky. Crimen y Castigo es considerado un clásico de la literatura.', '2025-09-30 17:52:52.379018', 23, 7, 9),
('9780486415666', 'Romeo y Julieta', 1597, 183, 'en', '', '', 'Una excelente obra de William Shakespeare. Romeo y Julieta es considerado un clásico de la literatura.', '2025-09-30 17:52:52.530749', 21, 7, 9),
('9780486600059', 'Teoría de la Relatividad', 1916, 188, 'en', '', '', 'Una excelente obra de Albert Einstein. Teoría de la Relatividad es considerado un clásico de la literatura.', '2025-09-30 17:52:52.429220', 24, 2, 9),
('9780553277470', 'Yo, Robot', 1950, 253, 'en', '', '', 'Una excelente obra de Isaac Asimov. Yo, Robot es considerado un clásico de la literatura.', '2025-09-30 17:52:52.509993', 11, 8, 1),
('9780553293357', 'Fundación', 1951, 244, 'en', '', '', 'Una excelente obra de Isaac Asimov. Fundación es considerado un clásico de la literatura.', '2025-09-30 17:52:52.392129', 11, 8, 1),
('9780553380163', 'Una Breve Historia del Tiempo', 1988, 256, 'en', '', '', 'Una excelente obra de Stephen Hawking. Una Breve Historia del Tiempo es considerado un clásico de la literatura.', '2025-09-30 17:52:52.424005', 25, 2, 1),
('9780679734528', 'Anna Karenina', 1878, 964, 'en', '', '', 'Una excelente obra de Leo Tolstoy. Anna Karenina es considerado un clásico de la literatura.', '2025-09-30 17:52:52.535807', 22, 7, 1),
('9780679783268', 'Guerra y Paz', 1869, 1225, 'en', '', '', 'Una excelente obra de Leo Tolstoy. Guerra y Paz es considerado un clásico de la literatura.', '2025-09-30 17:52:52.373962', 22, 7, 1),
('9780684801223', 'El Viejo y el Mar', 1952, 127, 'en', '', '', 'Una excelente obra de Ernest Hemingway. El Viejo y el Mar es considerado un clásico de la literatura.', '2025-09-30 17:52:52.465656', 17, 7, 1),
('9780684830490', 'Por Quién Doblan las Campanas', 1940, 471, 'en', '', '', 'Una excelente obra de Ernest Hemingway. Por Quién Doblan las Campanas es considerado un clásico de la literatura.', '2025-09-30 17:52:52.558980', 17, 7, 1),
('9780802130303', 'Rayuela', 1963, 635, 'es', '', '', 'Una excelente obra de Julio Cortázar. Rayuela es considerado un clásico de la literatura.', '2025-09-30 17:52:52.352953', 5, 1, 3),
('9781451673319', 'Fahrenheit 451', 1953, 249, 'en', '', '', 'Una excelente obra de Ray Bradbury. Fahrenheit 451 es considerado un clásico de la literatura.', '2025-09-30 17:52:52.403135', 13, 8, 1),
('9781451678192', 'Crónicas Marcianas', 1950, 222, 'en', '', '', 'Una excelente obra de Ray Bradbury. Crónicas Marcianas es considerado un clásico de la literatura.', '2025-09-30 17:52:52.520181', 13, 8, 1),
('9788420633442', 'Aura', 1962, 62, 'es', '', '', 'Una excelente obra de Carlos Fuentes. Aura es considerado un clásico de la literatura.', '2025-09-30 17:52:52.494860', 10, 1, 4),
('9788420633459', 'La Muerte de Artemio Cruz', 1962, 306, 'es', '', '', 'Una excelente obra de Carlos Fuentes. La Muerte de Artemio Cruz es considerado un clásico de la literatura.', '2025-09-30 17:52:52.601044', 10, 1, 4),
('9788420634258', 'La Región más Transparente', 1958, 498, 'es', '', '', 'Una excelente obra de Carlos Fuentes. La Región más Transparente es considerado un clásico de la literatura.', '2025-09-30 17:52:52.455392', 10, 1, 4),
('9788420635057', 'El Aleph', 1949, 174, 'es', '', '', 'Una excelente obra de Jorge Luis Borges. El Aleph es considerado un clásico de la literatura.', '2025-09-30 17:52:52.434560', 4, 1, 5),
('9788420674223', 'La Ciudad y los Perros', 1963, 409, 'es', '', '', 'Una excelente obra de Mario Vargas Llosa. La Ciudad y los Perros es considerado un clásico de la literatura.', '2025-09-30 17:52:52.478836', 3, 1, 4),
('9788420674230', 'La Fiesta del Chivo', 2000, 518, 'es', '', '', 'Una excelente obra de Mario Vargas Llosa. La Fiesta del Chivo es considerado un clásico de la literatura.', '2025-09-30 17:52:52.580486', 3, 1, 4),
('9788420675342', 'Los Cachorros', 1967, 113, 'es', '', '', 'Una excelente obra de Mario Vargas Llosa. Los Cachorros es considerado un clásico de la literatura.', '2025-09-30 17:52:52.575490', 3, 1, 4),
('9788432217141', 'Pedro Páramo', 1955, 124, 'es', '', '', 'Una excelente obra de Juan Rulfo. Pedro Páramo es considerado un clásico de la literatura.', '2025-09-30 17:52:52.473345', 26, 1, 2),
('9788437604947', 'Bodas de Sangre', 1933, 128, 'es', '', '', 'Una excelente obra de Federico García Lorca. Bodas de Sangre es considerado un clásico de la literatura.', '2025-09-30 17:52:52.439841', 7, 7, 7),
('9788437604954', 'Romance del Conde Arnaldos', 1928, 85, 'es', '', '', 'Una excelente obra de Federico García Lorca. Romance del Conde Arnaldos es considerado un clásico de la literatura.', '2025-09-30 17:52:52.484171', 7, 7, 7),
('9788437604961', 'La Casa de Bernarda Alba', 1936, 142, 'es', '', '', 'Una excelente obra de Federico García Lorca. La Casa de Bernarda Alba es considerado un clásico de la literatura.', '2025-09-30 17:52:52.590752', 7, 7, 7),
('9788437605123', 'Canto General', 1950, 543, 'es', '', '', 'Una excelente obra de Pablo Neruda. Canto General es considerado un clásico de la literatura.', '2025-09-30 17:52:52.499861', 8, 7, 7),
('9788437605130', 'Residencia en la Tierra', 1935, 324, 'es', '', '', 'Una excelente obra de Pablo Neruda. Residencia en la Tierra es considerado un clásico de la literatura.', '2025-09-30 17:52:52.595741', 8, 7, 7),
('9788437622546', 'El Laberinto de la Soledad', 1950, 191, 'es', '', '', 'Una excelente obra de Octavio Paz. El Laberinto de la Soledad es considerado un clásico de la literatura.', '2025-09-30 17:52:52.450452', 9, 6, 7),
('9788437622553', 'Libertad bajo Palabra', 1958, 267, 'es', '', '', 'Una excelente obra de Octavio Paz. Libertad bajo Palabra es considerado un clásico de la literatura.', '2025-09-30 17:52:52.504919', 9, 7, 7),
('9788437625423', 'Veinte Poemas de Amor', 1924, 96, 'es', '', '', 'Una excelente obra de Pablo Neruda. Veinte Poemas de Amor es considerado un clásico de la literatura.', '2025-09-30 17:52:52.445305', 8, 7, 7),
('9788478884456', 'Ficciones', 1944, 158, 'es', '', '', 'Una excelente obra de Jorge Luis Borges. Ficciones es considerado un clásico de la literatura.', '2025-09-30 17:52:52.489465', 4, 1, 5),
('9788478884463', 'El Hacedor', 1960, 108, 'es', '', '', 'Una excelente obra de Jorge Luis Borges. El Hacedor es considerado un clásico de la literatura.', '2025-09-30 17:52:52.585812', 4, 1, 5);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `ruben_autor`
--
ALTER TABLE `ruben_autor`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `ruben_categoria`
--
ALTER TABLE `ruben_categoria`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `ruben_editorial`
--
ALTER TABLE `ruben_editorial`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `ruben_libro`
--
ALTER TABLE `ruben_libro`
  ADD PRIMARY KEY (`isbn`),
  ADD KEY `ruben_libro_autor_id_d02be913_fk_ruben_autor_id` (`autor_id`),
  ADD KEY `ruben_libro_categoria_id_41a0cf07_fk_ruben_categoria_id` (`categoria_id`),
  ADD KEY `ruben_libro_editorial_id_cb2683a9_fk_ruben_editorial_id` (`editorial_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=41;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT de la tabla `ruben_autor`
--
ALTER TABLE `ruben_autor`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT de la tabla `ruben_categoria`
--
ALTER TABLE `ruben_categoria`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `ruben_editorial`
--
ALTER TABLE `ruben_editorial`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `ruben_libro`
--
ALTER TABLE `ruben_libro`
  ADD CONSTRAINT `ruben_libro_autor_id_d02be913_fk_ruben_autor_id` FOREIGN KEY (`autor_id`) REFERENCES `ruben_autor` (`id`),
  ADD CONSTRAINT `ruben_libro_categoria_id_41a0cf07_fk_ruben_categoria_id` FOREIGN KEY (`categoria_id`) REFERENCES `ruben_categoria` (`id`),
  ADD CONSTRAINT `ruben_libro_editorial_id_cb2683a9_fk_ruben_editorial_id` FOREIGN KEY (`editorial_id`) REFERENCES `ruben_editorial` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
