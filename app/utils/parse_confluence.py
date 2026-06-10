from bs4 import BeautifulSoup, NavigableString, Tag
import re

def extract_ordered_content(html_content):
    # Use Python's built-in parser to avoid requiring lxml as an extra dependency.
    soup = BeautifulSoup(html_content, "html.parser")
    content = []

    def process_node(node):
        if isinstance(node, NavigableString):
            text = node.strip()
            if text:
                content.append({"type": "text", "value": text})
            return

        tag = node.name if hasattr(node, 'name') else None

        # Başlıqlar
        if tag in ["h1", "h2", "h3", "h4"]:
            content.append({
                "type": "heading",
                "level": tag,
                "value": node.get_text(strip=True)
            })

        # Cədvəl
        elif tag == "table":
            rows = []
            for row in node.find_all("tr"):
                cells = [cell.get_text(separator=" ", strip=True) for cell in row.find_all(["th", "td"])]
                if any(cells):
                    rows.append(cells)
            if rows:
                content.append({"type": "table", "rows": rows})

        # Task
        elif tag == "ac:task":
            task_id = node.find("ac:task-id")
            status  = node.find("ac:task-status")
            body    = node.find("ac:task-body")
            content.append({
                "type": "task",
                "id":     task_id.text if task_id else None,
                "status": status.text  if status  else None,
                "value":  body.get_text(strip=True) if body else None,
            })

        # Status macro
        elif tag == "ac:structured-macro" and node.get("ac:name") == "status":
            title  = node.find("ac:parameter", {"ac:name": "title"})
            colour = node.find("ac:parameter", {"ac:name": "colour"})
            content.append({
                "type":   "status",
                "value":  title.text  if title  else None,
                "colour": colour.text if colour else None,
            })

        # Panel macro (mətn bloku)
        elif tag == "ac:structured-macro" and node.get("ac:name") == "panel":
            panel_body = node.find("ac:rich-text-body")
            if panel_body:
                content.append({"type": "panel_start"})
                for child in panel_body.children:
                    process_node(child)
                content.append({"type": "panel_end"})

        # Expand macro (CDATA daxil)
        elif tag == "ac:structured-macro" and node.get("ac:name") == "expand":
            title_param = node.find("ac:parameter", {"ac:name": "title"})
            content.append({
                "type":  "expand_title",
                "value": title_param.text if title_param else None,
            })
            # CDATA
            plain = node.find("ac:plain-text-body")
            if plain:
                raw   = str(plain)
                match = re.search(r'<!\[CDATA\[(.*?)\]\]>', raw, re.DOTALL)
                cdata = match.group(1).strip() if match else plain.get_text(strip=True)
                content.append({"type": "code", "value": cdata})
            # Rich text body
            rich = node.find("ac:rich-text-body")
            if rich:
                for child in rich.children:
                    process_node(child)

        # Şəkil
        elif tag == "ac:image":
            attachment = node.find("ri:attachment")
            if attachment:
                content.append({
                    "type":  "image",
                    "value": attachment.get("ri:filename"),
                })

        # Link
        elif tag == "a" and node.get("href"):
            content.append({
                "type":  "link",
                "value": node.get_text(strip=True),
                "href":  node["href"],
            })

        # Paragraph
        elif tag == "p":
            text = node.get_text(separator=" ", strip=True)
            if text:
                content.append({"type": "paragraph", "value": text})

        # Digər tag-lar üçün uşaqlara bax
        else:
            if hasattr(node, "children"):
                for child in node.children:
                    process_node(child)

    # Body-nin birinci səviyyəli uşaqlarını ardıcıl emal et
    body = soup.find("body") or soup
    for child in body.children:
        process_node(child)

    return content


# ── Çap et ──
def print_content(content):
    result_content = ''
    for item in content:
        t = item["type"]

        if t == "heading":
            prefix = "#" * int(item["level"][1])
            result_content += f"\n{prefix} {item['value']}"
            print(f"\n{prefix} {item['value']}")

        elif t == "table":
            print("\n[CƏDVƏL]")
            result_content += "\n[CƏDVƏL]"
            for row in item["rows"]:
                result_content += "  | " + " | ".join(row)
                print("  | " + " | ".join(row))

        elif t == "task":
            icon = "✅" if item["status"] == "complete" else "☐"
            result_content +=  f"  {icon} [{item['id']}] {item['value']}"
            print(f"  {icon} [{item['id']}] {item['value']}")

        elif t == "status":
            result_content += f"  [STATUS: {item['value']} ({item['colour']})]"
            print(f"  [STATUS: {item['value']} ({item['colour']})]")

        elif t == "panel_start":
            result_content += "\n┌─ PANEL ───────────────────"
            print("\n┌─ PANEL ───────────────────")

        elif t == "panel_end":
            result_content += "└───────────────────────────"
            print("└───────────────────────────")

        elif t == "expand_title":
            result_content += f"\n▶ {item['value']}"
            print(f"\n▶ {item['value']}")

        elif t == "code":
            result_content += f"  ```\n  {item['value']}\n  ```"
            print(f"  ```\n  {item['value']}\n  ```")

        elif t == "image":
            result_content += f"  🖼  {item['value']}"
            print(f"  🖼  {item['value']}")

        elif t == "link":
            result_content += f"  🔗 {item['value']} → {item['href']}"
            print(f"  🔗 {item['value']} → {item['href']}")

        elif t == "paragraph":
            result_content += f"  {item['value']}"
            print(f"  {item['value']}")
    
    return result_content


