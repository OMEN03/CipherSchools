def chunk_elements(elements, max_lines=100):
    """Split large code elements into smaller chunks"""
    chunked = []
    for element in elements:
        lines = element['code'].split('\n')
        if len(lines) <= max_lines:
            chunked.append(element)
        else:
            # Split into chunks
            for i in range(0, len(lines), max_lines):
                chunk_lines = lines[i:i+max_lines]
                chunked.append({
                    **element,
                    'code': '\n'.join(chunk_lines),
                    'start_line': element['start_line'] + i,
                    'end_line': element['start_line'] + i + len(chunk_lines) - 1
                })
    return chunked

def format_severity_badge(severity):
    """Return colored badge for severity"""
    colors = {
        'critical': '🔴',
        'high': '🟠',
        'medium': '🟡',
        'low': '🟢'
    }
    return colors.get(severity, '⚪')

def format_confidence_badge(confidence):
    """Return badge for confidence score"""
    if confidence >= 90:
        return '🟢'
    elif confidence >= 70:
        return '🟡'
    else:
        return '🔴'
