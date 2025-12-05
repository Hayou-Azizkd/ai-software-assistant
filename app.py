"""
Streamlit UI for AI Multi-Agent Project Assistant
MGL7320 - End-to-End PoC Demo
"""

import streamlit as st
import subprocess
from pathlib import Path
from typing import Optional, List
import re
from streamlit_mermaid import st_mermaid


# === Helper Functions ===

# Mapping domain keys to actual brief filenames
DOMAIN_FILES = {
    "hospital": "hospital_management.txt",
    "school": "school_management.txt",
    "ecommerce": "ecommerce_platform.txt",
    "hotel": "hotel_booking.txt",
    "restaurant": "restaurant_management.txt",
    "project": "project_management.txt"
}

def run_poc(domain: str, language: str) -> tuple[bool, str, str]:
    """
    Execute the PoC script using subprocess.
    
    Returns:
        tuple: (success: bool, stdout: str, stderr: str)
    """
    try:
        # Get the correct brief filename
        brief_filename = DOMAIN_FILES.get(domain)
        if not brief_filename:
            return False, "", f"Domaine inconnu: {domain}"
        
        # Get Python executable from current environment (venv)
        import sys
        python_exe = sys.executable
        
        # Use Python script directly instead of bash (cross-platform)
        result = subprocess.run(
            [
                python_exe, "-m", "src.run_poc",
                "--poc", "5",
                "--input", f"data/examples/briefs/{brief_filename}",
                "--output", f"pocs/poc5_end_to_end/output/{domain}",
                "--language", language,
                "--skip-tests"
            ],
            capture_output=True,
            text=True,
            timeout=600  # 10 minutes timeout
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Le processus a dépassé le délai de 10 minutes."
    except Exception as e:
        return False, "", f"Erreur lors de l'exécution: {str(e)}"


def read_markdown_file(file_path: Path) -> Optional[str]:
    """
    Read a markdown file and return its content.
    
    Returns:
        str or None: File content if exists, None otherwise
    """
    if file_path.exists() and file_path.is_file():
        try:
            return file_path.read_text(encoding='utf-8')
        except Exception as e:
            return f"⚠️ Erreur lors de la lecture du fichier: {str(e)}"
    return None


def list_files(directory: Path, prefix: str = "") -> List[str]:
    """
    List all files in a directory recursively.
    
    Returns:
        List[str]: List of relative file paths
    """
    if not directory.exists() or not directory.is_dir():
        return []
    
    files = []
    for item in sorted(directory.rglob("*")):
        if item.is_file():
            relative_path = item.relative_to(directory)
            files.append(f"{prefix}{relative_path}")
    return files


def extract_mermaid_diagrams(markdown_text: str) -> List[str]:
    """
    Extract Mermaid diagram code blocks from markdown.
    
    Returns:
        List[str]: List of Mermaid diagram code
    """
    if not markdown_text:
        return []
    
    # Pattern to match ```mermaid ... ``` blocks
    pattern = r'```mermaid\s*\n([\s\S]*?)```'
    matches = re.findall(pattern, markdown_text)
    return [match.strip() for match in matches]


# === Streamlit App Configuration ===

st.set_page_config(
    page_title="AI Project Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# === Sidebar ===

with st.sidebar:
    st.title("🤖 Configuration")
    
    st.markdown("---")
    
    # Project brief (display only)
    st.subheader("Project Brief")
    brief_text = st.text_area(
        "Décrivez votre projet (optionnel)",
        placeholder="Ex: Système de gestion hospitalière avec gestion des patients, rendez-vous, dossiers médicaux...",
        height=150,
        help="Ce champ est informatif uniquement. Le brief utilisé provient des fichiers exemples."
    )
    
    st.markdown("---")
    
    # Domain selection
    domain = st.selectbox(
        "Domain",
        options=["hospital", "school", "ecommerce", "hotel", "restaurant", "project"],
        index=0,
        help="Sélectionnez le domaine métier pour la génération"
    )
    
    # Language selection
    language = st.selectbox(
        "Language",
        options=["python", "node", "java"],
        index=0,
        help="Langage de programmation cible"
    )
    
    st.markdown("---")
    
    # Run button
    run_button = st.button("🚀 Run End-to-End PoC", type="primary", use_container_width=True)
    
    st.markdown("---")
    st.caption("MGL7320 - UQÀM - Automne 2025")


# === Main Content ===

st.title("🎯 AI Software Project Assistant – End-to-End Demo")

# Show selected configuration
col1, col2 = st.columns(2)
with col1:
    st.metric("Domaine sélectionné", domain.capitalize())
with col2:
    st.metric("Langage cible", language.upper())

# Define output directory
output_dir = Path(f"pocs/poc5_end_to_end/output/{domain}")
st.info(f"📂 Répertoire de sortie: `{output_dir}`")

st.markdown("---")

# === Execute PoC ===

if run_button:
    with st.spinner(f"⏳ Exécution du workflow end-to-end ({domain}/{language})..."):
        success, stdout, stderr = run_poc(domain, language)
    
    if success:
        st.success("✅ PoC exécuté avec succès!")
        if stdout:
            with st.expander("📋 Voir les logs d'exécution"):
                st.code(stdout, language="text")
    else:
        st.error("❌ Erreur lors de l'exécution du PoC")
        if stderr:
            st.code(stderr, language="text")
        st.stop()


# === Display Results in Tabs ===

if output_dir.exists():
    
    tab1, tab2, tab3 = st.tabs(["📋 Exigences", "🏗️ Architecture", "💻 Code & Déploiement"])
    
    # --- Tab 1: Requirements ---
    with tab1:
        st.subheader("Document d'Exigences")
        
        requirements_file = output_dir / "requirements.md"
        requirements_content = read_markdown_file(requirements_file)
        
        if requirements_content:
            st.markdown(requirements_content)
        else:
            st.info("ℹ️ Aucune exigence générée pour l'instant.")
    
    # --- Tab 2: Architecture ---
    with tab2:
        st.subheader("Document d'Architecture")
        
        architecture_file = output_dir / "architecture.md"
        architecture_content = read_markdown_file(architecture_file)
        
        if architecture_content:
            # Extract and render Mermaid diagrams
            mermaid_diagrams = extract_mermaid_diagrams(architecture_content)
            
            if mermaid_diagrams:
                st.markdown("### 📊 Diagrammes d'Architecture")
                for i, diagram in enumerate(mermaid_diagrams, 1):
                    with st.expander(f"Diagramme {i}", expanded=(i == 1)):
                        try:
                            st_mermaid(diagram, height=500)
                        except Exception as e:
                            st.error(f"Erreur de rendu du diagramme: {str(e)}")
                            st.code(diagram, language="mermaid")
                
                st.markdown("---")
            
            # Display full markdown content
            with st.expander("📄 Document complet (Markdown)", expanded=False):
                st.markdown(architecture_content)
        else:
            st.info("ℹ️ Aucune architecture générée pour l'instant.")
    
    # --- Tab 3: Code & Deployment ---
    with tab3:
        st.subheader("Artefacts Générés")
        
        src_dir = output_dir / "src"
        deployment_dir = output_dir / "deployment"
        
        has_artifacts = False
        
        # Code source
        if src_dir.exists():
            has_artifacts = True
            st.markdown("### 📦 Code Source")
            src_files = list_files(src_dir, prefix="📄 ")
            
            if src_files:
                for file in src_files:
                    st.markdown(f"- {file}")
                
                # Show file count
                st.caption(f"*Total: {len(src_files)} fichier(s)*")
            else:
                st.caption("*Aucun fichier trouvé*")
        
        # Deployment configs
        if deployment_dir.exists():
            has_artifacts = True
            st.markdown("### 🚀 Déploiement")
            deployment_files = list_files(deployment_dir, prefix="📄 ")
            
            if deployment_files:
                for file in deployment_files:
                    st.markdown(f"- {file}")
                
                # Show file count
                st.caption(f"*Total: {len(deployment_files)} fichier(s)*")
            else:
                st.caption("*Aucun fichier trouvé*")
        
        # No artifacts found
        if not has_artifacts:
            st.info("ℹ️ Aucun artefact de code ou de déploiement généré pour l'instant.")
            st.markdown("**Action**: Cliquez sur le bouton **🚀 Run End-to-End PoC** dans la barre latérale pour générer les artefacts.")

else:
    # Output directory doesn't exist yet
    st.warning("⚠️ Le répertoire de sortie n'existe pas encore.")
    st.markdown("""
    ### 🚀 Pour commencer:
    
    1. Sélectionnez un **domaine** et un **langage** dans la barre latérale
    2. Cliquez sur le bouton **🚀 Run End-to-End PoC**
    3. Attendez la fin de l'exécution (cela peut prendre quelques minutes)
    4. Les résultats s'afficheront dans les onglets ci-dessus
    
    ---
    
    ### 📚 Domaines disponibles:
    
    - **Hospital**: Système de gestion hospitalière
    - **School**: Système de gestion scolaire
    - **Ecommerce**: Plateforme de commerce électronique
    - **Library**: Système de gestion de bibliothèque
    """)


# === Footer ===

st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; padding: 20px;'>
        <p>🤖 <strong>AI-Agent Software Engineering Assistant</strong></p>
        <p>Projet MGL7320 - Ingénierie logicielle des systèmes d'IA</p>
        <p>UQÀM - Automne 2025</p>
    </div>
    """,
    unsafe_allow_html=True
)
