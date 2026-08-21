package a3_1_mod3_cs1.mounika

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.OpenableColumns
import android.widget.Button
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.WindowCompat
import a3_1_mod3_cs1.mounika.api.ApiService
import a3_1_mod3_cs1.mounika.api.RetrofitClient
import okhttp3.MediaType.Companion.toMediaTypeOrNull
import okhttp3.MultipartBody
import okhttp3.RequestBody.Companion.asRequestBody
import retrofit2.Call
import retrofit2.Callback
import retrofit2.Response
import java.io.File
import java.io.FileOutputStream

class DocumentUploadActivity : AppCompatActivity() {

    private lateinit var btnSelectFile: Button
    private lateinit var btnUpload: Button
    private lateinit var tvFileName: TextView
    private lateinit var progressBar: ProgressBar
    private lateinit var tvStatus: TextView

    private var selectedFileUri: Uri? = null
    private var selectedFileName: String = ""

    private val apiService = RetrofitClient.instance

    companion object {
        private const val PICK_PDF_REQUEST = 1
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        WindowCompat.setDecorFitsSystemWindows(window, false)
        setContentView(R.layout.activity_upload)

        initializeViews()
        setupClickListeners()
    }

    private fun initializeViews() {
        btnSelectFile = findViewById(R.id.btnSelectFile)
        btnUpload = findViewById(R.id.btnUpload)
        tvFileName = findViewById(R.id.tvFileName)
        progressBar = findViewById(R.id.progressBar)
        tvStatus = findViewById(R.id.tvStatus)

        btnUpload.isEnabled = false
        progressBar.visibility = android.view.View.GONE
    }

    private fun setupClickListeners() {
        btnSelectFile.setOnClickListener {
            selectPDFFile()
        }

        btnUpload.setOnClickListener {
            selectedFileUri?.let { uri ->
                uploadFile(uri)
            }
        }
    }

    private fun selectPDFFile() {
        val intent = Intent(Intent.ACTION_GET_CONTENT)
        intent.type = "application/pdf"
        startActivityForResult(intent, PICK_PDF_REQUEST)
    }

    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode == PICK_PDF_REQUEST && resultCode == RESULT_OK) {
            data?.data?.let { uri ->
                selectedFileUri = uri
                selectedFileName = getFileName(uri)
                tvFileName.text = "Selected: $selectedFileName"
                btnUpload.isEnabled = true
                tvStatus.text = ""
            }
        }
    }

    private fun getFileName(uri: Uri): String {
        var fileName = "unknown.pdf"
        val cursor = contentResolver.query(uri, null, null, null, null)
        cursor?.use {
            val nameIndex = it.getColumnIndex(OpenableColumns.DISPLAY_NAME)
            if (nameIndex != -1 && it.moveToFirst()) {
                fileName = it.getString(nameIndex)
            }
        }
        return fileName
    }

    private fun uploadFile(uri: Uri) {
        progressBar.visibility = android.view.View.VISIBLE
        tvStatus.text = "Uploading..."
        btnUpload.isEnabled = false
        btnSelectFile.isEnabled = false

        try {
            val inputStream = contentResolver.openInputStream(uri)
            val file = File(cacheDir, selectedFileName)
            FileOutputStream(file).use { outputStream ->
                inputStream?.copyTo(outputStream)
            }

            val requestFile = file.asRequestBody("application/pdf".toMediaTypeOrNull())
            val body = MultipartBody.Part.createFormData("file", file.name, requestFile)

            apiService.uploadDocument(body).enqueue(object : Callback<HashMap<String, Any>> {
                override fun onResponse(
                    call: Call<HashMap<String, Any>>,
                    response: Response<HashMap<String, Any>>
                ) {
                    progressBar.visibility = android.view.View.GONE
                    btnUpload.isEnabled = true
                    btnSelectFile.isEnabled = true

                    if (response.isSuccessful && response.body() != null) {
                        val result = response.body()
                        val message = result?.get("message") as? String ?: "Upload successful"
                        tvStatus.text = "✅ $message"
                        Toast.makeText(this@DocumentUploadActivity, message, Toast.LENGTH_LONG).show()

                        // Clear selection
                        selectedFileUri = null
                        selectedFileName = ""
                        tvFileName.text = "No file selected"
                        btnUpload.isEnabled = false
                    } else {
                        tvStatus.text = "❌ Upload failed"
                        Toast.makeText(this@DocumentUploadActivity, "Upload failed", Toast.LENGTH_SHORT).show()
                    }
                }

                override fun onFailure(call: Call<HashMap<String, Any>>, t: Throwable) {
                    progressBar.visibility = android.view.View.GONE
                    btnUpload.isEnabled = true
                    btnSelectFile.isEnabled = true
                    tvStatus.text = "❌ Error: ${t.message}"
                    Toast.makeText(this@DocumentUploadActivity, "Error: ${t.message}", Toast.LENGTH_SHORT).show()
                }
            })

        } catch (e: Exception) {
            progressBar.visibility = android.view.View.GONE
            btnUpload.isEnabled = true
            btnSelectFile.isEnabled = true
            tvStatus.text = "❌ Error: ${e.message}"
            Toast.makeText(this, "Error: ${e.message}", Toast.LENGTH_SHORT).show()
        }
    }
}