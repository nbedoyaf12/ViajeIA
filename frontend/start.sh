#!/bin/bash

# Script para iniciar el frontend de ViajeIA

echo "🚀 Iniciando ViajeIA Frontend..."
echo ""

cd "$(dirname "$0")"

# Verificar si las dependencias están instaladas
if [ ! -d "node_modules" ]; then
    echo "📥 Instalando dependencias..."
    npm install
fi

# Ejecutar el servidor de desarrollo
echo "✅ Iniciando servidor en http://localhost:3000"
echo ""
npm run dev

