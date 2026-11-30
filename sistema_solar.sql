--
-- PostgreSQL database dump
--

\restrict Qdcd97RhjccrRfMqyy9nk1k7LhW6msUYw5COqSWyBcrWXT0jqIyVwun0IRhSsl0

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-11-17 15:46:05

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 223 (class 1259 OID 16442)
-- Name: constelaciones; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.constelaciones (
    id integer NOT NULL,
    nombre character varying(50) NOT NULL,
    puntos jsonb NOT NULL,
    conexiones jsonb NOT NULL
);


ALTER TABLE public.constelaciones OWNER TO postgres;

--
-- TOC entry 222 (class 1259 OID 16441)
-- Name: constelaciones_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.constelaciones_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.constelaciones_id_seq OWNER TO postgres;

--
-- TOC entry 5037 (class 0 OID 0)
-- Dependencies: 222
-- Name: constelaciones_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.constelaciones_id_seq OWNED BY public.constelaciones.id;


--
-- TOC entry 219 (class 1259 OID 16387)
-- Name: cuerpos_celestes; Type: TABLE; Schema: public; Owner: administradores
--

CREATE TABLE public.cuerpos_celestes (
    id integer NOT NULL,
    nombre character varying(100) NOT NULL,
    tipo character varying(50) NOT NULL,
    masa numeric(15,6) NOT NULL,
    diametro numeric(15,2) NOT NULL,
    distancia_sol numeric(15,2) CONSTRAINT cuerpos_celestes_distacia_sol_not_null NOT NULL,
    color character varying(20) NOT NULL,
    composicion character varying(50) NOT NULL,
    padre_id integer
);


ALTER TABLE public.cuerpos_celestes OWNER TO administradores;

--
-- TOC entry 220 (class 1259 OID 16390)
-- Name: cuerpos_celestes_id_seq; Type: SEQUENCE; Schema: public; Owner: administradores
--

CREATE SEQUENCE public.cuerpos_celestes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.cuerpos_celestes_id_seq OWNER TO administradores;

--
-- TOC entry 5038 (class 0 OID 0)
-- Dependencies: 220
-- Name: cuerpos_celestes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: administradores
--

ALTER SEQUENCE public.cuerpos_celestes_id_seq OWNED BY public.cuerpos_celestes.id;


--
-- TOC entry 221 (class 1259 OID 16419)
-- Name: simulacion_estado; Type: TABLE; Schema: public; Owner: administradores
--

CREATE TABLE public.simulacion_estado (
    id integer NOT NULL,
    dias_simulados double precision DEFAULT 0 NOT NULL,
    velocidad double precision DEFAULT 10 NOT NULL,
    zoom double precision DEFAULT 1 NOT NULL,
    actualizado timestamp without time zone DEFAULT now(),
    cam_yaw double precision DEFAULT 0.5 NOT NULL,
    cam_pitch double precision DEFAULT 0.5 NOT NULL
);


ALTER TABLE public.simulacion_estado OWNER TO administradores;

--
-- TOC entry 4872 (class 2604 OID 16445)
-- Name: constelaciones id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.constelaciones ALTER COLUMN id SET DEFAULT nextval('public.constelaciones_id_seq'::regclass);


--
-- TOC entry 4865 (class 2604 OID 16391)
-- Name: cuerpos_celestes id; Type: DEFAULT; Schema: public; Owner: administradores
--

ALTER TABLE ONLY public.cuerpos_celestes ALTER COLUMN id SET DEFAULT nextval('public.cuerpos_celestes_id_seq'::regclass);


--
-- TOC entry 5031 (class 0 OID 16442)
-- Dependencies: 223
-- Data for Name: constelaciones; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.constelaciones (id, nombre, puntos, conexiones) FROM stdin;
1	Osa Mayor	[[0.08, 0.15], [0.13, 0.12], [0.18, 0.14], [0.23, 0.18], [0.28, 0.16], [0.33, 0.13], [0.38, 0.10]]	[[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]
2	Osa Menor	[[0.85, 0.10], [0.88, 0.16], [0.84, 0.22], [0.78, 0.25], [0.73, 0.22], [0.76, 0.17], [0.80, 0.20]]	[[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 2]]
3	Casiopea	[[0.55, 0.12], [0.60, 0.08], [0.65, 0.15], [0.70, 0.07], [0.75, 0.13]]	[[0, 1], [1, 2], [2, 3], [3, 4]]
4	Orión	[[0.25, 0.60], [0.35, 0.65], [0.29, 0.72], [0.31, 0.73], [0.33, 0.74], [0.27, 0.82], [0.37, 0.80]]	[[0, 2], [1, 4], [2, 3], [3, 4], [2, 5], [4, 6], [5, 6]]
5	Cruz del Sur	[[0.85, 0.70], [0.85, 0.85], [0.80, 0.78], [0.90, 0.78]]	[[0, 1], [2, 3]]
\.


--
-- TOC entry 5027 (class 0 OID 16387)
-- Dependencies: 219
-- Data for Name: cuerpos_celestes; Type: TABLE DATA; Schema: public; Owner: administradores
--

COPY public.cuerpos_celestes (id, nombre, tipo, masa, diametro, distancia_sol, color, composicion, padre_id) FROM stdin;
3	Tierra	Plaeta	1.000000	12742.00	149.60	#1A85FF	Rocosa (Nitrógeno y Oxígeno)	\N
9	Sol	Estrella	333000.000000	1391000.00	0.00	#FFD700	Plasma	\N
1	Mercurio	Planeta	0.055000	4879.00	57.90	#8C8C8C	Rocosa (Hierro y Níquel)	9
2	Venus	Planeta	0.815000	12104.00	108.20	#E6C229	Rocosa (Dióxido de Carbono)	9
4	Marte	Planeta	0.107000	6779.00	227.90	#D00000	Rocosa (Óxido de Hierro)	9
5	Júpiter	Planeta	317.800000	139820.00	778.50	#E68A45	Gaseosa (Hidrógeno y Helio)	9
6	Saturno	Planeta	95.200000	116460.00	1434.00	#E3C15B	Gaseosa  (Hidrógeno y Helio)	9
7	Urano	Planeta	14.500000	50724.00	2871.00	#A8DADC	Helada (Metano y Amoníaco)	9
8	Neptuno	Planeta	17.100000	49244.00	4495.10	#1D3557	Helada (Metano y Amoníaco)	9
13	Kepler	Planeta	5.000000	20380.00	5000.00	#008000	Sólido	9
14	Luna	Satélite	0.012300	3474.00	0.38	#808080	Sólido	3
15	Hector	Asteroide	0.000001	225.00	12.00	#800080	Metálico	5
\.


--
-- TOC entry 5029 (class 0 OID 16419)
-- Dependencies: 221
-- Data for Name: simulacion_estado; Type: TABLE DATA; Schema: public; Owner: administradores
--

COPY public.simulacion_estado (id, dias_simulados, velocidad, zoom, actualizado, cam_yaw, cam_pitch) FROM stdin;
1	0	0.1	1	2026-11-17 15:52:44.729547	0.5	0.5
\.


--
-- TOC entry 5039 (class 0 OID 0)
-- Dependencies: 222
-- Name: constelaciones_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.constelaciones_id_seq', 5, true);


--
-- TOC entry 5040 (class 0 OID 0)
-- Dependencies: 220
-- Name: cuerpos_celestes_id_seq; Type: SEQUENCE SET; Schema: public; Owner: administradores
--

SELECT pg_catalog.setval('public.cuerpos_celestes_id_seq', 15, true);


--
-- TOC entry 4878 (class 2606 OID 16453)
-- Name: constelaciones constelaciones_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.constelaciones
    ADD CONSTRAINT constelaciones_pkey PRIMARY KEY (id);


--
-- TOC entry 4874 (class 2606 OID 16400)
-- Name: cuerpos_celestes cuerpos_celestes_pkey; Type: CONSTRAINT; Schema: public; Owner: administradores
--

ALTER TABLE ONLY public.cuerpos_celestes
    ADD CONSTRAINT cuerpos_celestes_pkey PRIMARY KEY (id);


--
-- TOC entry 4876 (class 2606 OID 16431)
-- Name: simulacion_estado simulacion_estado_pkey; Type: CONSTRAINT; Schema: public; Owner: administradores
--

ALTER TABLE ONLY public.simulacion_estado
    ADD CONSTRAINT simulacion_estado_pkey PRIMARY KEY (id);


--
-- TOC entry 4879 (class 2606 OID 16436)
-- Name: cuerpos_celestes cuerpos_celestes_padre_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: administradores
--

ALTER TABLE ONLY public.cuerpos_celestes
    ADD CONSTRAINT cuerpos_celestes_padre_id_fkey FOREIGN KEY (padre_id) REFERENCES public.cuerpos_celestes(id) ON DELETE SET NULL;


-- Completed on 2026-11-17 15:46:05

--
-- PostgreSQL database dump complete
--

\unrestrict Qdcd97RhjccrRfMqyy9nk1k7LhW6msUYw5COqSWyBcrWXT0jqIyVwun0IRhSsl0

