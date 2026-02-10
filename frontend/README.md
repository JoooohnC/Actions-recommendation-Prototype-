# Frontend - Action Recommendation Engine

React-based web interface for querying conversations and viewing AI recommendations.

## Tech Stack

- **Framework**: React 18
- **Styling**: Tailwind CSS
- **Charts**: Recharts
- **Icons**: Lucide React
- **HTTP Client**: Axios

## Features

- 🔍 Natural language query interface
- 📊 Interactive analytics charts
- 💡 AI-generated recommendations with impact scoring
- 📝 Evidence viewer with conversation snippets
- 🎨 Responsive design with Tailwind CSS

## Development

```bash
# Install dependencies
npm install

# Start development server
npm start
```

App runs at http://localhost:3000

## Build for Production

```bash
npm run build
```

Creates optimized build in `build/` directory.

## Environment Variables

Create `.env.local` for local development:

```env
REACT_APP_API_URL=http://localhost:8000
```

For production (Vercel):
- Set `REACT_APP_API_URL` to your deployed backend URL

## Deployment (Vercel)

### Option 1: CLI
```bash
npm install -g vercel
vercel
```

### Option 2: GitHub Integration
1. Push to GitHub
2. Import project in Vercel dashboard
3. Set environment variable: `REACT_APP_API_URL`
4. Deploy

## Components

- **QueryInterface**: Search input and sample queries
- **RecommendationCard**: Display AI recommendations with metrics
- **EvidenceViewer**: Show supporting conversation excerpts
- **AnalyticsChart**: Visualize conversation patterns

## API Integration

All API calls are in `src/services/api.js`:

```javascript
import { queryConversations } from './services/api';

// Execute query
const results = await queryConversations("billing issues", 10);
```

## Customization

### Change Color Scheme

Edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: '#your-color',
    }
  }
}
```

### Add New Component

```bash
# Create new component
touch src/components/NewComponent.jsx

# Import in App.jsx
import NewComponent from './components/NewComponent';
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance

- Code splitting with React lazy loading
- Optimized bundle size (~300KB gzipped)
- Memoized chart components
- Debounced search input (optional enhancement)
