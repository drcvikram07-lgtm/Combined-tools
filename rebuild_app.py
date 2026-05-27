import os

def rebuild():
    app_path = 'app.py'
    
    with open(app_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    # Find the line where the Image Finder additions start
    # We saw in our earlier scan that line 2025 is where TOOL 7 comments begin
    # Let's search from the bottom for the first occurrence of "TOOL 7: IMAGE FINDER"
    start_idx = -1
    for idx, line in enumerate(lines):
        if 'TOOL 7: IMAGE FINDER' in line:
            start_idx = idx
            break
            
    if start_idx == -1:
        # If the tag is somehow missing, try finding 'elif tool_mode == "Image Finder":'
        for idx, line in enumerate(lines):
            if 'elif tool_mode == "Image Finder":' in line:
                start_idx = idx
                break
                
    if start_idx != -1:
        print(f"Found Image Finder start at index {start_idx + 1}")
        # Revert back to the line before it
        # Let's clean up any comments or duplicate blocks right above it if they were added
        original_lines = lines[:start_idx]
        # Make sure the last few lines are clean and match the original ending
        while original_lines and not original_lines[-1].strip():
            original_lines.pop()
            
        # The last line should be: st.warning("Please enter your API Key to proceed.") or st.warning("Please enter your API Key.")
        print("Last 3 lines of restored original app.py:")
        for line in original_lines[-3:]:
            print(line.strip())
    else:
        print("Could not find start tag, keeping current lines.")
        original_lines = lines

    # Create the clean image finder block
    image_finder_block = """

# ==========================================
# TOOL 7: IMAGE FINDER
# ==========================================
elif tool_mode == "Image Finder":
    st.header("🎨 Academic & Clinical Image Finder")
    st.markdown("Search, preview, and select high-quality clinical/academic images from public databases for your presentations and dissertations.")
    
    # Image search helper function
    def scrape_bing_images(query, count=20):
        import requests
        import re
        import html
        import json
        
        url = f"https://www.bing.com/images/search?q={requests.utils.quote(query)}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        try:
            res = requests.get(url, headers=headers, timeout=10)
            if res.status_code != 200:
                return []
            
            all_iusc = list(re.finditer(r'class="iusc"', res.text))
            results = []
            for match in all_iusc[:count]:
                start = match.start()
                tag_start = res.text.rfind('<', 0, start)
                tag_end = res.text.find('>', start)
                tag = res.text[tag_start:tag_end+1]
                
                m_match = re.search(r'\\sm="([^"]+)"', tag)
                if not m_match:
                    m_match = re.search(r"\\sm='([^']+)'", tag)
                    
                if m_match:
                    try:
                        m_val = html.unescape(m_match.group(1))
                        m_data = json.loads(m_val)
                        murl = m_data.get('murl')
                        purl = m_data.get('purl')
                        title = m_data.get('title') or m_data.get('desc') or "Dental Image"
                        # Clean search highlighting characters
                        title = title.replace('\\ue000', '').replace('\\ue001', '')
                        
                        img_chunk = res.text[tag_end:tag_end+2000]
                        img_match = re.search(r'<img[^>]+src="([^"]+)"', img_chunk)
                        turl = img_match.group(1) if img_match else None
                        if not turl:
                            img_match = re.search(r'<img[^>]+data-src="([^"]+)"', img_chunk)
                            turl = img_match.group(1) if img_match else None
                            
                        if murl:
                            results.append({
                                'murl': murl,
                                'turl': turl or murl,
                                'title': title,
                                'purl': purl
                            })
                    except Exception:
                        continue
            return results
        except Exception as e:
            st.error(f"Failed to fetch images: {e}")
            return []

    # Backend ZIP download and compilation function
    def compile_image_zip(selected_images):
        import io
        import zipfile
        import requests
        
        zip_buffer = io.BytesIO()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for idx, img in enumerate(selected_images):
                url = img['murl']
                try:
                    # Download high-res image
                    img_res = requests.get(url, headers=headers, timeout=5)
                    if img_res.status_code == 200:
                        # Deduce file extension
                        ext = "jpg"
                        if "png" in url.lower(): ext = "png"
                        elif "gif" in url.lower(): ext = "gif"
                        elif "webp" in url.lower(): ext = "webp"
                        
                        filename = f"image_{idx+1}.{ext}"
                        zip_file.writestr(filename, img_res.content)
                    else:
                        raise Exception("Failed to fetch full-res")
                except Exception:
                    # Fallback: try thumbnail
                    try:
                        thumb_res = requests.get(img['turl'], headers=headers, timeout=5)
                        if thumb_res.status_code == 200:
                            zip_file.writestr(f"image_{idx+1}_thumb.jpg", thumb_res.content)
                    except Exception:
                        continue
        zip_buffer.seek(0)
        return zip_buffer

    # Interface elements
    col_q, col_cnt = st.columns([3, 1])
    with col_q:
        query = st.text_input("Search Term / Topic", placeholder="e.g., ameloblastoma histology, Invisalign attachments, dental implants...")
    with col_cnt:
        count = st.slider("Images to Retrieve", min_value=5, max_value=50, value=20, step=5)
        
    search_triggered = st.button("🔍 Search Images", use_container_width=True)
    
    # Run the search
    if search_triggered and query:
        with st.spinner("Scraping high-quality clinical/academic images..."):
            results = scrape_bing_images(query, count)
            if results:
                st.session_state.image_search_results = results
                st.session_state.last_query = query
                # Reset selections and compiled zip
                for k in list(st.session_state.keys()):
                    if k.startswith("sel_img_"):
                        del st.session_state[k]
                if "compiled_zip" in st.session_state:
                    del st.session_state.compiled_zip
                st.success(f"Found {len(results)} images!")
            else:
                st.warning("No images found. Please try a different or more specific query.")
                if "image_search_results" in st.session_state:
                    del st.session_state.image_search_results

    # Render results and controls
    if "image_search_results" in st.session_state and st.session_state.image_search_results:
        # Attributions note
        st.caption("⚠️ Note: Images are scraped from free clinical/academic public resources. Please respect their original copyright and license terms.")
        
        # Grid selection counts
        current_selected = []
        for idx, img in enumerate(st.session_state.image_search_results):
            if st.session_state.get(f"sel_img_{idx}", False):
                current_selected.append(img)
                
        # Action Bar controls
        col_act1, col_act2, col_act3 = st.columns(3)
        with col_act1:
            if st.button("Select All", use_container_width=True):
                for idx in range(len(st.session_state.image_search_results)):
                    st.session_state[f"sel_img_{idx}"] = True
                st.rerun()
        with col_act2:
            if st.button("Deselect All", use_container_width=True):
                for idx in range(len(st.session_state.image_search_results)):
                    st.session_state[f"sel_img_{idx}"] = False
                st.rerun()
        with col_act3:
            st.metric("Selected Images", f"{len(current_selected)} / {len(st.session_state.image_search_results)}")

        # Check if selection changed to clear cached bundle
        current_selected_urls = [img['murl'] for img in current_selected]
        if "last_selected_urls" in st.session_state and st.session_state.last_selected_urls != current_selected_urls:
            if "compiled_zip" in st.session_state:
                del st.session_state.compiled_zip
        st.session_state.last_selected_urls = current_selected_urls

        # Bundle & Download section
        if current_selected:
            st.markdown("---")
            if "compiled_zip" not in st.session_state:
                if st.button(f"📦 Bundle {len(current_selected)} Selected Images", use_container_width=True):
                    with st.spinner("Downloading selected images and compiling ZIP on the backend..."):
                        zip_data = compile_image_zip(current_selected)
                        st.session_state.compiled_zip = zip_data.getvalue()
                        st.session_state.compiled_count = len(current_selected)
                        st.rerun()
            else:
                st.success(f"🎉 Successfully bundled {st.session_state.compiled_count} images!")
                st.download_button(
                    label="📥 Download Selected Images ZIP",
                    data=st.session_state.compiled_zip,
                    file_name=f"{st.session_state.last_query.replace(' ', '_')}_images.zip",
                    mime="application/zip",
                    use_container_width=True
                )
                if st.button("🔄 Re-bundle / Update Selection", use_container_width=True):
                    if "compiled_zip" in st.session_state:
                        del st.session_state.compiled_zip
                    st.rerun()
                    
            st.markdown("---")
            
        # Display the elegant Grid
        cols = st.columns(3)
        for idx, img in enumerate(st.session_state.image_search_results):
            col = cols[idx % 3]
            with col:
                with st.container(border=True):
                    # Thumbnail Image
                    st.image(img['turl'], use_container_width=True)
                    # Title
                    st.markdown(f"**{img['title'][:40]}...**" if len(img['title']) > 40 else f"**{img['title']}**")
                    # Links
                    st.markdown(f"[🔗 High-Res]({img['murl']}) | [🌐 Source Page]({img['purl']})")
                    # Checkbox
                    st.checkbox("Select", key=f"sel_img_{idx}")
"""
    
    # Write the clean lines and new block back to app.py
    with open(app_path, 'w', encoding='utf-8') as f:
        f.writelines(original_lines)
        f.write(image_finder_block)
        
    print("Rebuilt app.py successfully!")

if __name__ == '__main__':
    rebuild()
