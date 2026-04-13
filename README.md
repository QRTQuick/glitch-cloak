# Glitch Clock

Unified Web Service Management Platform

## Overview

Glitch Clock is a centralized control tower for Vercel deployments, Google Search indexing, and GitHub codebases. It provides freelancers, small businesses, and enterprises with a fast, specialized dashboard to manage their web services.

## Features

- **Vercel Integration**: Monitor deployments and parse logs with Rust WASM
- **Google Search Console**: Request instant indexing and track coverage
- **GitHub Integration**: Browse codebase snapshots
- **Pricing Plans**: Small Business (Free during beta) and Enterprise (₦100,000/year)

## Technology Stack

- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Backend**: Python Django + Django REST Framework
- **Database**: PostgreSQL (Neon)
- **Caching**: Redis
- **WASM**: Rust for log parsing
- **Hosting**: Vercel
- **Auth**: Firebase

## Development Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Rust WASM

```bash
cd rust-wasm
cargo build --target wasm32-unknown-unknown
wasm-pack build --target web
```

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for details.

## Contact

Email: quickredtech@gmail.com  
Phone: 07062423270