<?php include 'includes/header.php'; ?>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SPA Example</title>
    <style>
        /* Basic styling - customize as needed */
        .loading { display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(255,255,255,0.8); z-index: 1000; }
        header { position: fixed; top: 0; width: 100%; transition: transform 0.3s ease; }
        header.scroll-up { transform: translateY(0); }
        header.scroll-down { transform: translateY(-100%); }
        .mobile-menu { display: none; }
        nav ul { display: flex; list-style: none; }
        nav a.active { font-weight: bold; }
        @media (max-width: 768px) {
            .mobile-menu { display: block; }
            nav ul { display: none; flex-direction: column; }
        }
    </style>
</head>
<body>
    <header>
        <nav>
            <button class="mobile-menu">☰</button>
            <ul>
                <li><a href="#home" data-page="home">Home</a></li>
                <li><a href="#home" data-page="home">Home</a></li>
                <li><a href="#contact" data-page="contact">Contact</a></li>
                <li><a href="#donate" data-page="donate">Donate</a></li>
            </ul>
        </nav>
    </header>

    <div id="loading-indicator" class="loading">Loading...</div>
    
    <main id="main-content">
        <!-- Content will be loaded here dynamically -->
    </main>

    <script src="static/js/main.js"></script>
</body>
<?php include 'includes/footer.php'; ?>