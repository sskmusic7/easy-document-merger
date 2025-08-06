# Easy Document Merger

A modern, drag-and-drop web application for merging multiple text files into a single document.

## Features

- 🎯 **Drag & Drop Interface** - Simply drag files onto the page
- 📁 **Multiple File Support** - Merge .txt, .md, .log, .csv, .py, .js, .html, .css files
- ⚙️ **Customizable Options** - Choose header styles, separators, and output format
- 📊 **File Statistics** - View file sizes and modification dates
- 📋 **Table of Contents** - Optional automatic TOC generation
- 🎨 **Modern UI** - Beautiful gradient design with smooth animations
- 📱 **Responsive Design** - Works on desktop and mobile devices

## Deployment to Netlify

This is a static HTML application that can be deployed to Netlify with zero configuration.

### Option 1: Drag & Drop Deployment

1. Go to [netlify.com](https://netlify.com)
2. Sign up or log in to your account
3. Drag and drop the entire project folder to the Netlify dashboard
4. Your site will be deployed automatically!

### Option 2: Git Deployment

1. Push your code to a Git repository (GitHub, GitLab, etc.)
2. Connect your repository to Netlify
3. Netlify will automatically deploy your site

### Option 3: Netlify CLI

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Login to Netlify
netlify login

# Deploy the site
netlify deploy --prod --dir=.
```

## File Structure

```
Document Merger/
├── index.html              # Main application file
├── images/                 # Image assets
│   ├── SSK Music New Logo.png
│   └── white logo 2.png
└── README.md              # This file
```

## How to Use

1. **Add Files**: Drag and drop files onto the drop zone or click "Browse Files"
2. **Configure Options**: Choose header style, separators, and other settings
3. **Merge**: Click "Merge Documents" to combine your files
4. **Download**: Download the merged document when complete

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## License

This project is open source and available under the MIT License. 