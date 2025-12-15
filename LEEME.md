# Manufacturing Cost & Operations Simulator

Un sistema web modular para modelar procesos de manufactura, calcular costos de producción y analizar KPIs operacionales mediante simulaciones basadas en escenarios.

## Características Principales

### Modelado de Manufactura
- Gestión de productos y Bill of Materials (BOM)
- Definición de centros de trabajo y operaciones
- Configuración de secuencias de enrutamiento
- Gestión de horarios de turnos

### Motor de Costos
- Cálculo de costos de materiales
- Costos de mano de obra por operación
- Asignación de costos indirectos
- Análisis de costo unitario y por lote

### Capacidad y Rendimiento
- Cálculo de capacidad por centro de trabajo
- Análisis de utilización de recursos
- Estimación de throughput
- Cálculo de tiempo de ciclo y lead time

### KPIs Industriales
- OEE (Overall Equipment Effectiveness)
  - Disponibilidad
  - Rendimiento
  - Calidad
- Utilización de capacidad
- Varianza de costos entre escenarios

### Análisis de Escenarios
- Creación de múltiples escenarios por producto
- Comparación lado a lado
- Análisis de impacto de cambios
- Simulaciones tipo "qué pasaría si"

### Visualización y Reportes
- Dashboards interactivos
- Gráficos y tablas
- Indicadores de KPI
- Exportación a CSV

## Stack Tecnológico

### Backend
- **FastAPI**: Framework web moderno de Python
- **SQLAlchemy**: ORM para gestión de base de datos
- **Pydantic**: Validación de datos
- **PostgreSQL**: Base de datos relacional

### Frontend
- **React 18**: Biblioteca de UI con TypeScript
- **Tailwind CSS**: Framework de estilos utility-first
- **Recharts**: Biblioteca de visualización de datos
- **Framer Motion**: Animaciones fluidas
- **Lucide React**: Iconos modernos

### Infraestructura
- **Docker & Docker Compose**: Contenerización
- **Vite**: Build tool y dev server
- Despliegue local-first

## Diseño de UI Innovador

Este proyecto implementa una interfaz de usuario moderna y diferente:

- **Sin barra lateral fija tradicional**: Navegación en header transparente con efecto glassmorphism
- **Diseño tipo "command center"**: Tarjetas flotantes con animaciones suaves
- **Colores únicos**: Gradientes vibrantes de púrpura, índigo y rosa
- **Componentes elevados**: Cards con hover effects y sombras dinámicas
- **Responsive design**: Adaptable a todos los tamaños de pantalla
- **Micro-interacciones**: Animaciones sutiles que mejoran la experiencia

## Inicio Rápido

### Requisitos Previos
- Docker y Docker Compose instalados
- Git (opcional)

### Instalación

1. Clona o descarga el proyecto:
```bash
cd manufacturing-cost-simulator
```

2. Crea el archivo de entorno del backend:
```bash
cd backend
cp .env.example .env
cd ..
```

3. Inicia la aplicación con Docker:
```bash
docker-compose up -d
```

4. Carga datos de ejemplo:
```bash
docker-compose exec backend python -m app.utils.seed_data
```

5. Accede a la aplicación:
- Frontend: http://localhost:3000
- API Backend: http://localhost:8000
- Documentación API: http://localhost:8000/docs

## Estructura del Proyecto

```
manufacturing-cost-simulator/
├── backend/
│   ├── app/
│   │   ├── api/              # Endpoints REST
│   │   ├── core/             # Configuración central
│   │   ├── models/           # Modelos de base de datos
│   │   ├── schemas/          # Schemas de Pydantic
│   │   ├── services/         # Lógica de negocio
│   │   └── utils/            # Utilidades y seed data
│   ├── tests/                # Tests del backend
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/       # Componentes React
│   │   ├── pages/            # Páginas principales
│   │   ├── services/         # Servicios de API
│   │   ├── types/            # Tipos TypeScript
│   │   └── utils/            # Utilidades
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
├── README.md
├── LEEME.md
├── SETUP.md
├── API_DOCUMENTATION.md
├── USER_GUIDE.md
└── LICENSE
```

## Documentación

- **[SETUP.md](SETUP.md)**: Guía detallada de instalación y configuración
- **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)**: Referencia completa de la API REST
- **[USER_GUIDE.md](USER_GUIDE.md)**: Manual de usuario paso a paso

## Casos de Uso

### Ingenieros Industriales
- Modelar procesos de manufactura completos
- Calcular costos estándar de productos
- Analizar capacidad de producción
- Optimizar secuencias de operaciones

### Analistas de Operaciones
- Ejecutar simulaciones de escenarios
- Comparar alternativas de producción
- Identificar cuellos de botella
- Evaluar impacto de cambios operacionales

### Gerentes de Manufactura
- Visualizar KPIs en tiempo real
- Tomar decisiones basadas en datos
- Planificar capacidad futura
- Justificar inversiones en equipos

### Ingenieros de Costos
- Calcular costos de manufactura precisos
- Desglosar costos por componente
- Analizar varianzas de costo
- Apoyar decisiones de pricing

## Alcance del Proyecto

### Incluido (MVP)
- Modelado completo de procesos
- Cálculos determinísticos de costos
- Análisis de capacidad y KPIs
- Comparación de escenarios
- Dashboards interactivos
- Despliegue local

### No Incluido (Futuras Versiones)
- Funcionalidad ERP completa
- Scheduling avanzado con optimización
- Integración con IoT o MES
- Contabilidad financiera
- Gestión multi-planta

## Ejemplo de Flujo de Trabajo

1. **Configuración Inicial**
   - Definir centros de trabajo con tarifas
   - Crear operaciones con tiempos estándar
   - Configurar horarios de turnos

2. **Definición de Producto**
   - Crear producto con código y nombre
   - Agregar componentes del BOM con costos
   - Definir routing con secuencia de operaciones

3. **Creación de Escenarios**
   - Crear escenario con demanda específica
   - Seleccionar horario de turnos
   - Definir tamaño de lote

4. **Simulación**
   - Ejecutar simulación del escenario
   - Revisar resultados de costos
   - Analizar métricas de OEE
   - Evaluar utilización de capacidad

5. **Análisis Comparativo**
   - Crear escenarios alternativos
   - Comparar costos y KPIs
   - Identificar mejor alternativa
   - Tomar decisión informada

## Características Técnicas

### Arquitectura Modular
- Separación clara entre capas
- API RESTful con OpenAPI
- Modelos tipados con validación
- Código mantenible y escalable

### Cálculos de Ingeniería
- **Costo de material**: Suma de (cantidad × costo unitario) de componentes BOM
- **Costo de mano de obra**: Suma de (tiempo × tarifa laboral) por operación
- **Costo indirecto**: Suma de (tiempo × tarifa overhead) por operación
- **OEE**: Disponibilidad × Rendimiento × Calidad
- **Throughput**: (Tiempo disponible × OEE) / Tiempo de ciclo
- **Utilización**: (Tiempo requerido / Tiempo disponible) × 100

### Performance
- Cálculos ejecutados en menos de 2 segundos
- Respuestas de API optimizadas
- Frontend con lazy loading
- Caché cuando es apropiado

## Contribuciones

Este es un proyecto personal. Si encuentras bugs o tienes sugerencias, por favor abre un issue.

## Licencia

MIT License - Ver archivo [LICENSE](LICENSE) para detalles.

## Contacto

Para preguntas sobre el proyecto, por favor abre un issue en el repositorio.

## Agradecimientos

Este proyecto fue desarrollado como una solución profesional para análisis de costos y operaciones de manufactura, siguiendo las mejores prácticas de ingeniería de software.
