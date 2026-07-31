import os
import shutil
import subprocess
import sys
import music21
import gradio as gr
from PIL import Image

# ================= 0. 目录与文件整理 =================
CACHE_DIR = "./temp_cache"     # 临时缓存（每次运行清空）
OUTPUT_DIR = "./output"        # 最终导出目录

def init_directories():
    """初始化目录并清空缓存，保证文件干净"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if os.path.exists(CACHE_DIR):
        shutil.rmtree(CACHE_DIR)
    os.makedirs(CACHE_DIR, exist_ok=True)

# ================= 1. 图片预处理 (清晰度优化) =================
def resize_image_for_fast_omr(image_path, target_width=1600):
    img = Image.open(image_path)
    w, h = img.size

    if w > target_width:
        ratio = target_width / float(w)
        new_height = int(float(h) * float(ratio))
        img = img.resize((target_width, new_height), Image.Resampling.LANCZOS)
    
    base_name = os.path.basename(image_path)
    resized_path = os.path.join(CACHE_DIR, f"resized_{base_name}")
    img.save(resized_path, quality=95)
    return resized_path

# ================= 2. 核心 OMR 识别与多页原样拼接 =================
def batch_omr_process(image_paths):
    """处理上传的多张图片，完整保留钢琴双手声部与和弦，拼接为原始 Score"""
    if not image_paths:
        return None

    combined_score = music21.stream.Score()

    for idx, img_item in enumerate(image_paths, 1):
        # 兼容性修复：防範 Gradio 传入 TemporaryFileWrapper 对象
        if hasattr(img_item, 'name'):
            img_path = img_item.name
        elif isinstance(img_item, dict) and 'name' in img_item:
            img_path = img_item['name']
        else:
            img_path = str(img_item)

        print(f"正在识别第 {idx}/{len(image_paths)} 页: {os.path.basename(img_path)} ...")
        optimized_img = resize_image_for_fast_omr(img_path)

        page_output_dir = os.path.join(CACHE_DIR, f"page_{idx}")
        os.makedirs(page_output_dir, exist_ok=True)

        cmd = f'"{sys.executable}" -m oemer.ete "{optimized_img}" -o "{page_output_dir}"'
        result = subprocess.run(cmd, shell=True)

        if result.returncode == 0:
            base_name = os.path.splitext(os.path.basename(optimized_img))[0]
            xml_file = os.path.join(page_output_dir, f"{base_name}.musicxml")
            
            if os.path.exists(xml_file):
                page_score = music21.converter.parse(xml_file)
                
                # 第一页直接作为基底结构（保留高低音双声部轨）
                if idx == 1:
                    combined_score = page_score
                else:
                    # 后面页数的音轨，对应拼接进第一页的声部中，不做任何音符删减
                    for p_idx, part in enumerate(page_score.parts):
                        if p_idx < len(combined_score.parts):
                            for element in part.flatten().notesAndRests:
                                combined_score.parts[p_idx].append(element)

    raw_xml_path = os.path.join(CACHE_DIR, "combined_raw.musicxml")
    combined_score.write("musicxml", fp=raw_xml_path)
    return raw_xml_path

# ================= 3. 萨克斯移调转换 =================
def process_transposition(input_xml_path, output_xml_path, interval_str, instrument_obj):
    score = music21.converter.parse(input_xml_path)
    melody_part = score.parts[0] # 取主旋律轨

    # 单簧管/萨克斯无法演奏和弦，因此在此处提取最高音
    for element in list(melody_part.recurse().getElementsByClass('Chord')):
        highest_pitch = element.sortAscending().pitches[-1]
        new_note = music21.note.Note(highest_pitch, quarterLength=element.duration.quarterLength)
        element.activeSite.replace(element, new_note)

    # 音程移调与写入乐器
    trans_interval = music21.interval.Interval(interval_str)
    transposed_part = melody_part.transpose(trans_interval)
    transposed_part.insert(0, instrument_obj)

    # 导出 XML
    new_score = music21.stream.Score()
    new_score.append(transposed_part)
    new_score.write("musicxml", fp=output_xml_path)

# ================= 4. Gradio 网页后台响应逻辑 =================
def convert_sheet_music(image_files, export_raw, export_alto, export_tenor):
    if not image_files:
        return "⚠️ 请先上传至少一张乐谱图片！", None

    if not (export_raw or export_alto or export_tenor):
        return "⚠️ 请至少勾选一种导出格式！", None

    init_directories()
    
    print("开始处理上传的图片...")
    raw_xml = batch_omr_process(image_files)
    
    if not raw_xml:
        return "❌ 乐谱识别失败，请检查图片清晰度。", None

    output_files = []

    # 1. 导出原始钢琴谱：原封不动，完整保留和弦与双手声部
    if export_raw:
        out_path = os.path.join(OUTPUT_DIR, "01_Original_Piano_Score.musicxml")
        shutil.copy(raw_xml, out_path)
        output_files.append(out_path)

    # 2. 导出中音萨克斯 (Eb 调)
    if export_alto:
        out_path = os.path.join(OUTPUT_DIR, "02_Alto_Sax_Eb.musicxml")
        process_transposition(raw_xml, out_path, "-m3", music21.instrument.AltoSaxophone())
        output_files.append(out_path)

    # 3. 导出次中音萨克斯 (Bb 调)
    if export_tenor:
        out_path = os.path.join(OUTPUT_DIR, "03_Tenor_Sax_Bb.musicxml")
        process_transposition(raw_xml, out_path, "M2", music21.instrument.TenorSaxophone())
        output_files.append(out_path)

    return f"🎉 转换完成！已按要求生成乐谱。", output_files

# ================= 5. 构建 Web 界面 (Gradio) =================
with gr.Blocks(title="Sheet2XML - 智能乐谱转换器") as demo:
    gr.Markdown("# 🎵 Sheet2XML 乐谱识别与转换工具")
    gr.Markdown("上传钢琴乐谱照片，一键生成完整的未修改 MusicXML 文件。")

    with gr.Row():
        with gr.Column(scale=1):
            file_input = gr.File(
                label="上传乐谱图片 (可多选/拖拽)", 
                file_count="multiple", 
                file_types=["image"]
            )
            
            gr.Markdown("### 🎯 选择需要导出的格式")
            cb_raw = gr.Checkbox(label="完整原始钢琴谱 (完整保留双手与和弦)", value=True)
            cb_alto = gr.Checkbox(label="中音萨克斯 Eb 调 (Alto Sax)", value=False)
            cb_tenor = gr.Checkbox(label="次中音萨克斯 Bb 调 (Tenor Sax)", value=False)
            
            btn_submit = gr.Button("🚀 开始转换", variant="primary")

        with gr.Column(scale=1):
            status_output = gr.Textbox(label="运行状态", interactive=False)
            file_output = gr.File(label="生成结果下载 (直接拖入 MuseScore)", file_count="multiple")

    btn_submit.click(
        fn=convert_sheet_music,
        inputs=[file_input, cb_raw, cb_alto, cb_tenor],
        outputs=[status_output, file_output]
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7861, share=False)