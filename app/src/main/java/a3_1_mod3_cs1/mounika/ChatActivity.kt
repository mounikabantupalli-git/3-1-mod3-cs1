package a3_1_mod3_cs1.mounika

import android.os.Bundle
import android.view.View
import android.widget.*
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.WindowCompat
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import a3_1_mod3_cs1.mounika.adapters.MessageAdapter
import a3_1_mod3_cs1.mounika.api.RetrofitClient
import a3_1_mod3_cs1.mounika.api.models.Question
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import retrofit2.HttpException

class ChatActivity : AppCompatActivity() {

    private lateinit var rvMessages: RecyclerView
    private lateinit var etQuestion: EditText
    private lateinit var btnSend: Button
    private lateinit var progressBar: ProgressBar

    private lateinit var messageAdapter: MessageAdapter
    private val messages = mutableListOf<Pair<String, Boolean>>() // text, isUser

    private val apiService = RetrofitClient.instance

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        WindowCompat.setDecorFitsSystemWindows(window, false)
        setContentView(R.layout.activity_chat)

        initializeViews()
        setupRecyclerView()
        setupClickListeners()

        // Add welcome message
        addMessage("Hello! I'm your document assistant. Upload a PDF document first, then ask me questions about it.", false)
    }

    private fun initializeViews() {
        rvMessages = findViewById(R.id.rvMessages)
        etQuestion = findViewById(R.id.etQuestion)
        btnSend = findViewById(R.id.btnSend)
        progressBar = findViewById(R.id.progressBar)
    }

    private fun setupRecyclerView() {
        messageAdapter = MessageAdapter(messages)
        rvMessages.layoutManager = LinearLayoutManager(this)
        rvMessages.adapter = messageAdapter
    }

    private fun setupClickListeners() {
        btnSend.setOnClickListener {
            sendQuestion()
        }

        etQuestion.setOnKeyListener { _, keyCode, event ->
            if (keyCode == android.view.KeyEvent.KEYCODE_ENTER && event.action == android.view.KeyEvent.ACTION_DOWN) {
                sendQuestion()
                true
            } else {
                false
            }
        }
    }

    private fun sendQuestion() {
        val question = etQuestion.text.toString().trim()
        if (question.isEmpty()) {
            Toast.makeText(this, "Please enter a question", Toast.LENGTH_SHORT).show()
            return
        }

        // Add user message
        addMessage(question, true)
        etQuestion.text.clear()

        // Show loading
        progressBar.visibility = View.VISIBLE
        btnSend.isEnabled = false

        // Send to backend
        CoroutineScope(Dispatchers.IO).launch {
            try {
                val response = apiService.askQuestion(Question(question))
                withContext(Dispatchers.Main) {
                    progressBar.visibility = View.GONE
                    btnSend.isEnabled = true

                    if (response.isSuccessful && response.body() != null) {
                        val answer = response.body()!!
                        addMessage(answer.answer, false)
                    } else {
                        addMessage("Error: ${response.code()} - ${response.message()}", false)
                    }
                }
            } catch (e: HttpException) {
                withContext(Dispatchers.Main) {
                    progressBar.visibility = View.GONE
                    btnSend.isEnabled = true
                    addMessage("Error: ${e.message()}", false)
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) {
                    progressBar.visibility = View.GONE
                    btnSend.isEnabled = true
                    addMessage("Error: ${e.message}", false)
                }
            }
        }
    }

    private fun addMessage(text: String, isUser: Boolean) {
        messages.add(Pair(text, isUser))
        messageAdapter.notifyItemInserted(messages.size - 1)
        rvMessages.scrollToPosition(messages.size - 1)
    }
}