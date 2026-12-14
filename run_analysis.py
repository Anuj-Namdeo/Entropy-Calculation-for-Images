from pathlib import Path
import pandas as pd
from src.spectral_analysis import analyze_image

# ============================================================
# CONFIGURATION
# ============================================================

IMAGE_ROOT = Path("data/images")
RESULTS_DIR = Path("results")
OUTPUT_FILE = RESULTS_DIR / "spectral_entropy_results.csv"

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def get_category(image_path: Path) -> str:
    """
    Category is taken from the parent folder name.
    """
    return image_path.parent.name


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # --------------------------------------------------------
    # Find all images
    # --------------------------------------------------------
    image_files = sorted([
        path for path in IMAGE_ROOT.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    ])

    if not image_files:
        print("No images found.\nPut images inside data/images/<category>/")
        return

    print(f"Found {len(image_files)} image(s).\n" + "-" * 60)

    results = []
    failed_images = []

    # --------------------------------------------------------
    # Analyze every image
    # --------------------------------------------------------
    for i, image_path in enumerate(image_files, start=1):
        print(f"[{i}/{len(image_files)}] Analyzing: {image_path}")

        try:
            analysis = analyze_image(str(image_path))
            result = {
                "category": get_category(image_path),
                "image_name": image_path.name,
                "image_path": str(image_path),
                "entropy_R": analysis["entropy_R"],
                "entropy_G": analysis["entropy_G"],
                "entropy_B": analysis["entropy_B"],
                "entropy_RGB_mean": analysis["entropy_RGB_mean"],
                "spectral_slope": analysis["spectral_slope"],
            }
            results.append(result)

        except Exception as exc:
            print(f"ERROR: {image_path}\nReason: {exc}")
            failed_images.append(str(image_path))

    if not results:
        print("No images were successfully analyzed.")
        return

    # --------------------------------------------------------
    # Create DataFrame & Save
    # --------------------------------------------------------
    df = pd.DataFrame(results)

    try:
        df.to_csv(OUTPUT_FILE, index=False)
    except PermissionError:
        print("\nPermission denied while saving CSV. Close it if open in another app.")
        return

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    print(f"Successfully analyzed: {len(results)}")
    print(f"Failed: {len(failed_images)}")
    print(f"Results saved to: {OUTPUT_FILE}\n")

    print("\nAverage Results by Category:")
    # Group by category and calculate the mean for entropy and slope
    average_df = df.groupby("category")[["entropy_RGB_mean", "spectral_slope"]].mean()
    print(average_df)


if __name__ == "__main__":
    main()