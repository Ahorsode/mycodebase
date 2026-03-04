#!/bin/bash

echo "Starting Prestige Events PHP Backend..."
echo ""

# Check if composer dependencies are installed
if [ ! -d "vendor" ]; then
    echo "Installing Composer dependencies..."
    composer install
    echo ""
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found!"
    echo "Please copy .env.php.example to .env and configure your settings."
    echo ""
    exit 1
fi

echo "Starting PHP development server on http://localhost:8000"
echo "Press Ctrl+C to stop the server"
echo ""

cd public
php -S localhost:8000
