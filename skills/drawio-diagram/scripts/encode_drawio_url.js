#!/usr/bin/env node
/**
 * draw.io URL encoder
 * 
 * 将 drawio XML 压缩编码为可直接在浏览器打开的 #R URL
 * 
 * draw.io 解码流程: decodeURIComponent(hash) → atob() → pako.inflateRaw()
 * 因此编码流程: XML → deflateRaw → 标准 base64 → encodeURIComponent → 拼接 #R
 * 
 * 用法:
 *   node encode_drawio_url.js <input.drawio> [output_url.txt]
 *   
 *   如果不指定输出文件，将直接打印 URL 到 stdout
 */

const fs = require('fs');
const zlib = require('zlib');
const path = require('path');

function encodeDrawioUrl(xmlContent) {
  // Step 1: Raw deflate (NOT zlib, NOT gzip — must be raw deflate)
  const compressed = zlib.deflateRawSync(Buffer.from(xmlContent, 'utf-8'));
  
  // Step 2: Standard base64 (NOT URL-safe base64)
  // draw.io uses atob() which only accepts standard base64 with +, /, =
  const b64 = compressed.toString('base64');
  
  // Step 3: encodeURIComponent to make it URL-safe
  // This converts + → %2B, / → %2F, = → %3D
  const urlEncoded = encodeURIComponent(b64);
  
  // Step 4: Assemble the final URL
  const url = `https://app.diagrams.net/#R${urlEncoded}`;
  
  return {
    url,
    stats: {
      originalLength: xmlContent.length,
      compressedUrlLength: url.length,
      compressionRatio: (url.length / xmlContent.length * 100).toFixed(1) + '%'
    }
  };
}

function verifyUrl(url, originalXml) {
  // Simulate draw.io's decode: decodeURIComponent → atob (base64 decode) → inflateRaw
  const hash = url.split('#R')[1];
  const decoded = decodeURIComponent(hash);
  const buf = Buffer.from(decoded, 'base64');
  const inflated = zlib.inflateRawSync(buf).toString('utf-8');
  return inflated === originalXml;
}

// CLI mode
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    // Read from stdin
    let input = '';
    process.stdin.setEncoding('utf-8');
    process.stdin.on('data', chunk => input += chunk);
    process.stdin.on('end', () => {
      const result = encodeDrawioUrl(input.trim());
      console.log(result.url);
      console.error(`[INFO] 原始 XML: ${result.stats.originalLength} 字符`);
      console.error(`[INFO] URL 长度: ${result.stats.compressedUrlLength} 字符`);
      console.error(`[INFO] 压缩率: ${result.stats.compressionRatio}`);
    });
  } else {
    const inputFile = args[0];
    const outputFile = args[1];
    
    const xml = fs.readFileSync(inputFile, 'utf-8');
    const result = encodeDrawioUrl(xml);
    
    // Verify roundtrip
    const verified = verifyUrl(result.url, xml);
    
    if (outputFile) {
      fs.writeFileSync(outputFile, result.url, 'utf-8');
      console.log(`✅ URL 已写入: ${outputFile}`);
    } else {
      console.log(result.url);
    }
    
    console.error(`[INFO] 原始 XML: ${result.stats.originalLength} 字符`);
    console.error(`[INFO] URL 长度: ${result.stats.compressedUrlLength} 字符`);
    console.error(`[INFO] 压缩率: ${result.stats.compressionRatio}`);
    console.error(`[INFO] 编码验证: ${verified ? '✅ 通过' : '❌ 失败'}`);
  }
}

module.exports = { encodeDrawioUrl, verifyUrl };
