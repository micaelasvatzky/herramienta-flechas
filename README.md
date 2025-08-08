# Aplicación de Flechas - MVP

Una aplicación simple que permite a los usuarios seleccionar flechas y ver la última selección en tiempo real en una pantalla anfitriona.

## 🚀 Características

- **Página de Usuario**: Interfaz moderna con 4 botones de flechas (arriba, abajo, izquierda, derecha)
- **Pantalla Anfitriona**: Muestra la última flecha seleccionada en grande y el historial completo
- **Tiempo Real**: Actualización automática cada segundo
- **Diseño Responsivo**: Funciona en dispositivos móviles y de escritorio

## 📁 Estructura del Proyecto

```
MVP Flechas/
├── app.py              # Backend Flask
├── usuario.html        # Página del usuario
├── anfitrion.html      # Pantalla anfitriona
├── requirements.txt    # Dependencias Python
└── README.md          # Este archivo
```

## 🛠️ Instalación y Ejecución

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación
```bash
python app.py
```

### 3. Acceder a la aplicación
- **Página de Usuario**: http://localhost:5000/ o http://localhost:5000/usuario
- **Pantalla Anfitriona**: http://localhost:5000/anfitrion

## 🎯 Cómo Usar

1. **Abrir la página de usuario** en un navegador
2. **Hacer clic en cualquier flecha** para enviarla al servidor
3. **Abrir la pantalla anfitriona** en otra pestaña o dispositivo
4. **Ver la última flecha** actualizándose en tiempo real
5. **Observar el historial** de todas las flechas seleccionadas

## 🔧 API Endpoints

- `POST /set_arrow` - Enviar una nueva flecha
- `GET /get_arrow` - Obtener la última flecha y el historial
- `GET /usuario` - Página del usuario
- `GET /anfitrion` - Pantalla anfitriona

## 🎨 Características del Diseño

- **Gradientes modernos** y efectos visuales
- **Botones verdes** con texto blanco en la página de usuario
- **Animaciones suaves** en botones y elementos
- **Diseño glassmorphism** en la pantalla anfitriona
- **Responsive design** para diferentes tamaños de pantalla
- **Feedback visual** en interacciones

## 🔄 Funcionalidad en Tiempo Real

- La pantalla anfitriona se actualiza automáticamente cada segundo
- El historial se muestra en orden cronológico (izquierda a derecha)
- Las flechas en el historial tienen efectos hover
- La última flecha tiene una animación de pulso

## 🚀 Tecnologías Utilizadas

- **Backend**: Python + Flask
- **Frontend**: HTML5 + CSS3 + JavaScript
- **Comunicación**: Fetch API
- **Estilo**: CSS Grid, Flexbox, Gradientes, Animaciones

## 📱 Compatibilidad

- ✅ Navegadores modernos (Chrome, Firefox, Safari, Edge)
- ✅ Dispositivos móviles
- ✅ Tablets y pantallas grandes
- ✅ Múltiples usuarios simultáneos
