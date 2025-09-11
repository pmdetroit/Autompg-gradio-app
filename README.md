# Auto MPG Gradio App

Simple Gradio interface for exploring the Auto MPG dataset.

## Windows Container

Build and run the Windows container:

```powershell
docker build -t autompg-app .
docker run -p 7860:7860 autompg-app
```

The build step downloads the dataset so it is bundled inside the image.
