#!/bin/bash

# Script para iniciar el backend de ViajeIA
# Ejecutar desde la carpeta backend o desde la raíz del proyecto

echo "🚀 Iniciando ViajeIA Backend..."
echo ""

# Detectar si estamos en la carpeta backend o en la raíz
if [ -d "../.venv" ]; then
    # Estamos en la carpeta backend
    VENV_PATH="../.venv"
elif [ -d ".venv" ]; then
    # Estamos en la raíz
    VENV_PATH=".venv"
    cd backend
else
    # Crear entorno virtual en la raíz
    echo "📦 Creando entorno virtual..."
    python3 -m venv .venv
    VENV_PATH=".venv"
    cd backend 2>/dev/null || true
fi

# Activar el entorno virtual
echo "🔧 Activando entorno virtual..."
source "$VENV_PATH/bin/activate"

# Verificar si las dependencias están instaladas
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📥 Instalando dependencias..."
    pip install -r requirements.txt
fi

# Ejecutar el servidor
echo "✅ Iniciando servidor en http://localhost:8000"
echo ""
python main.py

